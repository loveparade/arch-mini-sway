function fish_prompt
    # 用户名
    set_color $fish_color_user
    echo -n (whoami)
    set_color normal
    echo -n " "

    # 路径
    set_color $fish_color_cwd
    echo -n (prompt_pwd)
    set_color normal

    # git 分支（带图标）
    if command -q git; and git rev-parse --is-inside-work-tree >/dev/null 2>&1
        set -l branch (git symbolic-ref --short HEAD 2>/dev/null; or git rev-parse --short HEAD 2>/dev/null)
        set -l dirty ""
        if not git diff --quiet 2>/dev/null; or not git diff --cached --quiet 2>/dev/null
            set dirty "*"
        end
        set_color $fish_color_param
        echo -n "  ⎇ $branch$dirty "
        set_color normal
    end

    # 箭头
    set_color $fish_color_end
    echo -n " ➜  "
    set_color normal
end
