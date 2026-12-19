# Read-only comparison with the selected Skill. Never starts or retries a worker.
require 'json'
require 'yaml'
require 'digest'

def check(value, message)
  raise ArgumentError, message unless value
end

def verify_scope(packet)
  scope = packet.fetch('write_scope')
  check(scope.is_a?(Hash), 'Invalid write scope')
  root, task, scratch = %w[root task scratch].map do |key|
    path = scope.fetch(key)
    check(path.is_a?(String) && path.start_with?('/') && !path.include?("\0") &&
          File.directory?(path) && File.realpath(path) == path, 'Expected canonical existing directories')
    path
  end
  check(root != '/' && task.start_with?(root + '/') && File.dirname(scratch) == task,
        'Write scope escapes assignment')
  stat = File.stat(scratch)
  check(stat.uid == Process.uid && (stat.mode & 0777) == 0700, 'Scratch must be private')
  pin = Digest::SHA256.hexdigest(JSON.generate([packet['role'], root, task, scratch, stat.dev, stat.ino]))
  if packet.key?('actual')
    check(scope['pin'] == pin && scope['status'] == 'confined', 'Write scope unverified or violated')
  else
    check(Dir.empty?(scratch), 'Use fresh scratch for each assignment')
  end
  pin
end

begin
  check([[], ['--confined']].include?(ARGV.drop(1)), 'Unknown dispatch options')
  require_relative 'dispatch_v6'
  packet = strict_json(File.binread(ARGV.fetch(0)))
  check(packet.is_a?(Hash), 'Expected dispatch object')
  version = packet.fetch('version')
  arm = packet['arm']
  if version == 6
    raw, expected = v6_dispatch(packet)
  else
    raw = File.read(File.expand_path('../workflow.yaml', __dir__))
    workflow = YAML.safe_load(raw)
    expected = workflow.fetch('stages').map { |row| [row.fetch('role'), row] }.to_h
    expected['coordinator'] = workflow.fetch('coordinator')
    case version
    when workflow.fetch('version')
      check(arm.nil?, 'Unexpected experiment arm for v4')
    when workflow.fetch('experiment').fetch('version')
      approval = packet.fetch('approval')
      check(approval.is_a?(Hash) && approval.fetch('ref').is_a?(String) && !approval['ref'].strip.empty? &&
            approval.fetch('arm') == arm && approval.fetch('target') == packet.fetch('target') &&
            packet['target'].is_a?(String) && !packet['target'].strip.empty?, 'Approval mismatch')
      check(workflow['experiment'].fetch('inherit_v4_arms').include?(arm),
            'Separate model-change review required')
    else
      raise ArgumentError, 'Unknown workflow version'
    end
  end
  role = packet.fetch('role')
  row = expected.fetch(role)
  effort = packet.fetch('complex', false) == true && (version != 6 || row.key?('complex_effort')) ? 'complex_effort' : 'effort'
  settings = {'provider' => row.fetch('provider'), 'model' => row.fetch('model'),
              'effort' => row.fetch(effort)}
  check(packet.fetch('requested') == settings, 'Requested settings mismatch')
  check(!packet.key?('actual') || packet['actual'] == settings, 'Runtime settings mismatch')
  result = {status: 'MATCH', version: version, arm: arm, role: role,
            expected: settings, runtime_checked: packet.key?('actual'),
            workflow_sha256: Digest::SHA256.hexdigest(raw)}
  if packet.key?('write_scope') || ARGV.include?('--confined')
    result[:scope_pin] = verify_scope(packet)
    # A path pin or successful terminal probe cannot attest a native worker.
    result[:media] = 'BLOCKED'
    result[:native_worker] = 'UNVERIFIED'
    if ARGV.include?('--confined')
      puts JSON.generate(result.merge(status: 'BLOCKED', paths: 'MATCH',
                                      reason: 'No verified pre-start isolation for native Orca workers'))
      exit 2
    end
  end
  puts JSON.generate(result)
rescue KeyError, IndexError, TypeError, ArgumentError, JSON::ParserError, Psych::Exception, SystemCallError => e
  puts JSON.generate(status: 'BLOCKED', reason: e.instance_of?(ArgumentError) ? e.message : e.class.name)
  exit 2
end
