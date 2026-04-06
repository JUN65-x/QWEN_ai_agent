# Snapshot file
# Unset all aliases to avoid conflicts with functions
unalias -a 2>/dev/null || true
shopt -s expand_aliases
# Check for rg availability
if ! (unalias rg 2>/dev/null; command -v rg) >/dev/null 2>&1; then
  alias rg=''\''C:\Users\jun\AppData\Roaming\npm\node_modules\@anthropic-ai\claude-code\vendor\ripgrep\x64-win32\rg.exe'\'''
fi
export PATH='/c/Users/jun/bin:/mingw64/bin:/usr/local/bin:/usr/bin:/bin:/mingw64/bin:/usr/bin:/c/Users/jun/bin:/c/Program Files (x86)/Common Files/Intel/Shared Libraries/redist/intel64/compiler:/c/Windows/system32:/c/Windows:/c/Windows/System32/Wbem:/c/Windows/System32/WindowsPowerShell/v1.0:/c/Windows/System32/OpenSSH:/c/Program Files/NVIDIA Corporation/NVIDIA app/NvDLISR:/c/Program Files/dotnet:/c/Program Files (x86)/Windows Kits/10/Windows Performance Toolkit:/cmd:/d/c++setting/MinGW/bin:/c/ProgramData/chocolatey/bin:/c/Program Files/nodejs:/d/python/Scripts:/d/python:/c/Users/jun/AppData/Local/Programs/Python/Launcher:/c/Users/jun/AppData/Local/Microsoft/WindowsApps:/d/Microsoft VS Code/bin:/c/Users/jun/AppData/Local/GitHubDesktop/bin:/c/Users/jun/AppData/Local/Programs/Ollama:/d/select_c++/ucrt64/bin:/c/Users/jun/AppData/Roaming/npm:/usr/bin/vendor_perl:/usr/bin/core_perl'
