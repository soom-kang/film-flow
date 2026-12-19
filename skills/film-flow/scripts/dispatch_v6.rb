# Read-only validation. Snapshot pins must come from the owner's Run binding.
require 'find'

class UniqueObject < Hash
  def []=(key, value)
    raise ArgumentError, 'Duplicate JSON key' if key?(key)
    super
  end
end

def strict_json(bytes)
  text = bytes.dup.force_encoding('UTF-8')
  check(text.valid_encoding?, 'Invalid UTF-8')
  JSON.parse(text, object_class: UniqueObject)
end

def exact(obj, keys)
  check(obj.is_a?(Hash) && obj.keys.sort == keys.sort, 'Unexpected fields')
end

def snapshot_policy(packet)
  root = packet.fetch('snapshot_root')
  check(root.is_a?(String) && root != '/' && File.realpath(root) == root, 'Invalid snapshot root')
  path = File.join(root, 'manifest.json')
  check(!File.symlink?(path) && File.file?(path), 'Invalid manifest')
  raw = File.binread(path)
  check(Digest::SHA256.hexdigest(raw) == packet.fetch('snapshot_sha256'), 'Snapshot mismatch')
  manifest = strict_json(raw)
  exact(manifest, %w[files mode terra_enabled])
  check(manifest['mode'] == packet.fetch('mode') &&
        manifest['terra_enabled'] == packet.fetch('terra_enabled'), 'Binding mismatch')
  files = manifest['files']
  check(files.is_a?(Hash) && files.key?('workflow-v6.json') &&
        files.key?('scripts/dispatch_check.rb'), 'Incomplete snapshot')
  Find.find(root) do |file|
    check(!File.symlink?(file), 'Link in snapshot')
    next if File.directory?(file) || file == path
    check(files.key?(file.delete_prefix(root + '/')), 'Unexpected snapshot file')
  end
  policy = nil
  files.each do |name, entry|
    exact(entry, %w[mode sha256])
    file = File.join(root, name)
    check(!name.start_with?('/') && File.realpath(file) == file && File.file?(file) &&
          entry['mode'].is_a?(Integer) && (File.stat(file).mode & 07777) == entry['mode'],
          'Invalid snapshot path or mode')
    bytes = File.binread(file)
    check(Digest::SHA256.hexdigest(bytes) == entry['sha256'], 'Snapshot file changed')
    policy = bytes if name == 'workflow-v6.json'
  end
  check(Digest::SHA256.hexdigest(policy) == packet.fetch('policy_sha256'), 'Policy mismatch')
  policy
end

def v6_dispatch(packet)
  fields = %w[version mode role requested policy_sha256 snapshot_root snapshot_sha256 terra_enabled]
  exact(packet, fields + (packet.keys & %w[complex actual write_scope]))
  check(packet['version'].eql?(6) && [true, false].include?(packet.fetch('complex', false)) &&
        [true, false].include?(packet['terra_enabled']), 'Invalid packet type')
  raw = snapshot_policy(packet)
  policy = strict_json(raw)
  exact(policy, %w[version default roles modes])
  check(policy['version'].eql?(6) && policy['default'] == 'balanced', 'Invalid policy')
  exact(policy['modes'], %w[balanced quality-first])
  common = policy['roles']
  exact(common, %w[coordinator source_preparation source_analysis secondary_analysis narrative_analysis
                   visual_analysis visual_review creative_planner rough_editor precision_editor
                   technical_reviewer direction_reviewer finishing_editor])
  overrides = %w[visual_analysis visual_review creative_planner direction_reviewer scene_renderer scene_selector]
  policy['modes'].each do |name, mode|
    exact(mode, %w[terra_enabled overrides])
    check([true, false].include?(mode['terra_enabled']) &&
          (name == 'balanced' || mode['terra_enabled']), 'Invalid Terra setting')
    exact(mode['overrides'], name == 'balanced' ? [] : overrides)
  end
  [common, policy['modes']['quality-first']['overrides']].each do |table|
    table.each do |role, row|
      keys = %w[provider model effort]
      keys << 'complex_effort' if table.equal?(common) && %w[creative_planner direction_reviewer].include?(role)
      exact(row, keys)
      check(%w[codex claude antigravity].include?(row['provider']) &&
            row['model'].is_a?(String) && row['model'].match?(/\A[a-z0-9.-]+\z/) &&
            %w[medium high xhigh].include?(row['effort']) &&
            row.fetch('complex_effort', 'xhigh') == 'xhigh', 'Invalid policy settings')
    end
  end
  mode = packet['mode']
  expected = common.merge(policy['modes'].fetch(mode)['overrides'])
  unless packet['terra_enabled']
    check(mode == 'balanced', 'Terra required')
    expected.delete('visual_analysis')
    expected.delete('visual_review')
  end
  [raw, expected]
end
