# ==============================================================================
# Environment Variables & PATH Configuration
# ==============================================================================
# Java JDK configuration (macOS 에서 JDK 가 있을 때만 설정)
if [ -d /Library/Java/JavaVirtualMachines/microsoft-11.jdk/Contents/Home ]; then
    export JAVA_HOME=/Library/Java/JavaVirtualMachines/microsoft-11.jdk/Contents/Home
elif [ -x /usr/libexec/java_home ] && /usr/libexec/java_home >/dev/null 2>&1; then
    export JAVA_HOME="$(/usr/libexec/java_home)"
fi
if [ -n "$JAVA_HOME" ]; then
    export PATH="$JAVA_HOME/bin:$PATH"
fi

# Prepend custom binary directories to system PATH
export PATH="$HOME/.local/bin:$PATH"

# Node Version Manager (설치되어 있을 때만)
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"

# History Configuration (Linux 등 /etc/zshrc 에 기본값이 없는 환경 대비)
HISTFILE="${HISTFILE:-$HOME/.zsh_history}"
HISTSIZE=10000
SAVEHIST=20000
setopt APPEND_HISTORY
setopt HIST_IGNORE_DUPS
setopt HIST_IGNORE_SPACE



# ==============================================================================
# Shell Behavior & Keybindings
# ==============================================================================
# Enable Vi editing mode on command line
bindkey -v



# ==============================================================================
# Shared Aliases
# ==============================================================================
if [ -f "$HOME/.aliases" ]; then
    source "$HOME/.aliases"
fi

# ==============================================================================
# Prompt Customization & Git Integration
# ==============================================================================
# Load version control system (vcs_info) module
autoload -Uz vcs_info

# Hook to refresh git status before every prompt display
precmd() { vcs_info }

# Set git branch format string
zstyle ':vcs_info:git:*' formats 'on %b'

# Enable parameter and command substitution in prompt strings
setopt PROMPT_SUBST

# Left prompt: <username><current_working_directory> >
PROMPT='%n%~ > '

# Right prompt: Display active git branch name
RPROMPT=\$vcs_info_msg_0_

# ==============================================================================
# Machine-local overrides (git 미추적)
# ==============================================================================
if [ -f "$HOME/.zshrc.local" ]; then
    source "$HOME/.zshrc.local"
fi
