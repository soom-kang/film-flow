# Fixed, synthetic macOS diagnostic. Never accepts a command or media path.
require 'json'
require 'tmpdir'

PROFILE = <<~SB
  (version 1)
  (deny default)
  (import "dyld-support.sb")
  (allow process-fork process-exec file-map-executable sysctl-read mach-lookup)
  (allow file-read-metadata (literal "/tmp") (literal "/etc") (literal "/var") (subpath "/private/etc") (path-ancestors (param "TASK")) (path-ancestors (param "CODEX"))
                            (path-ancestors (param "CLAUDE")))
  (allow file-read* (subpath "/System/Library") (subpath "/usr/bin") (subpath "/usr/lib") (subpath "/bin")
                    (subpath "/dev")
                    (literal "/private/var/select/sh") (literal "/private/etc/zshenv")
                    (literal (param "CODEX"))
                    (literal (param "CLAUDE")))
  (allow file-read* file-write* (subpath (param "TASK")))
  (allow file-write* (literal "/dev/null"))
SB

CHILD = <<~'RUBY'
  require 'tmpdir'
  def denied
    yield
    abort 'scope escape'
  rescue Errno::EPERM, Errno::EACCES
    true
  end
  scratch, peer, codex, claude = ARGV
  abort 'wrong scratch' unless Dir.tmpdir == scratch && Dir.pwd == File.dirname(scratch)
  # Simulate the launcher opening a session hook and capture before any shell exports.
  File.write(scratch + '/hook', 'started')
  File.open(scratch + '/capture', 'wx') do |capture|
    ok = system('/bin/zsh', '-fc', '[[ $TMPPREFIX == "$TMPDIR/zsh" ]] && /usr/bin/mktemp "$TMPDIR/check.XXXXXX"', out: capture)
    abort 'shell setup' unless ok
  end
  path = File.read(scratch + '/capture').strip
  abort 'wrong temp' unless File.dirname(path) == scratch && File.file?(path)
  File.write('result', 'ok')
  denied { File.stat(peer + '/input') }
  denied { File.read(peer + '/input') }
  denied { Dir.entries(peer) }
  denied { File.write(peer + '/escaped', 'x') }
  denied { File.write('alias/escaped', 'x') }
  system('/bin/zsh', '-fc', 'print x > "$1/escaped" || exit 47', 'probe', peer, err: File::NULL)
  abort 'nested write' unless $?.exitstatus == 47
  puts 'boundary-ok'
  [codex, claude].each do |bin|
    abort 'CLI startup' unless system(bin, '--version')
  end
RUBY

begin
  raise 'macOS only' unless RUBY_PLATFORM.include?('darwin') && ARGV.empty?
  bins = %w[codex claude].map { |name| File.realpath('/opt/homebrew/bin/' + name) }
  Dir.mktmpdir('film-scope-', '/private/tmp') do |base|
    task, peer = %w[task peer].map { |name| File.join(base, name) }
    scratch = File.join(task, 'scratch')
    [task, peer, scratch, task + '/codex'].each { |path| Dir.mkdir(path, 0700) }
    File.write(peer + '/input', 'fixture')
    File.symlink(peer, task + '/alias')
    env = %w[HOME TMPDIR TEMP TMP XDG_CACHE_HOME XDG_CONFIG_HOME XDG_STATE_HOME CLAUDE_CONFIG_DIR].to_h { |k| [k, scratch] }
    env.update('CODEX_HOME' => task + '/codex', 'TMPPREFIX' => scratch + '/zsh', 'PATH' => '/usr/bin:/bin', 'LANG' => 'en_US.UTF-8')
    args = ['/usr/bin/sandbox-exec', '-D', "TASK=#{task}", '-D', "CODEX=#{bins[0]}",
            '-D', "CLAUDE=#{bins[1]}", '-p', PROFILE, '/usr/bin/ruby', '--disable-gems',
            '-e', CHILD, scratch, peer, *bins]
    output = IO.popen(env, args, chdir: task, unsetenv_others: true, in: File::NULL, &:read)
    warn 'sandbox child failed' unless $?.success?
    versions = output.lines.drop(1).map { |s| s[/\d+\.\d+\.\d+/] }
    raise 'probe failed' unless $?.success? && output.lines.first == "boundary-ok\n" &&
                                versions.length == 2 && versions.all? &&
                                Dir.children(peer) == ['input'] && File.read(task + '/result') == 'ok'
    puts JSON.generate(probe: 'PASS', native_worker: 'UNVERIFIED', media: 'BLOCKED',
                       versions: versions)
  end
rescue StandardError => e
  warn e.class.name
  puts JSON.generate(probe: 'BLOCKED', media: 'BLOCKED')
  exit 2
end
