"""The version reported by `transcribe.py --capabilities`.

Bump it when the command-line contract changes (flags, exit codes, the JSON
result line), or the contract of plugin_runner.py does, so calling tools and
the plugin skill can tell which behavior they are talking to.
"""

__version__ = "1.2.0"
