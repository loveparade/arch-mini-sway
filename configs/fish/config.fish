# 代理（与 bash 保持一致）
set -gx http_proxy  http://127.0.0.1:7897
set -gx https_proxy $http_proxy
set -gx ftp_proxy   $http_proxy
set -gx all_proxy   socks5h://127.0.0.1:7897
set -gx no_proxy    localhost,127.0.0.1,::1,192.168.0.0/16,10.0.0.0/8,172.16.0.0/12,*.local

# 本地脚本目录
contains ~/.local/bin $PATH; or set -gx PATH ~/.local/bin $PATH

if status is-interactive
    set -g fish_greeting ""
end

# >>> FISH-COLORS
# 深海鲸 · 气泡青 #5eacd8
set -g fish_color_normal cfe4f5
set -g fish_color_command 5eacd8
set -g fish_color_param a9c8e8
set -g fish_color_keyword 8fd4f0
set -g fish_color_quote 8fd4b8
set -g fish_color_redirection 9fb8e8
set -g fish_color_end d8b98a
set -g fish_color_comment 6f8faf
set -g fish_color_error cf8b80
set -g fish_color_gray 51677e
set -g fish_color_selection --background=12496e
set -g fish_color_search_match --background=1a4f78
set -g fish_color_option 8fd4b8
set -g fish_color_operator 8fd4f0
set -g fish_color_escape cf8b80
set -g fish_color_autosuggestion 51677e
set -g fish_color_cancel cf8b80
set -g fish_color_cwd 7fd6d6
set -g fish_color_user 8fd4b8
set -g fish_color_host 5eacd8
set -g fish_color_host_remote 8fd4b8
set -g fish_color_status cf8b80
set -g fish_pager_color_progress 6f8faf
set -g fish_pager_color_prefix 8fd4f0
set -g fish_pager_color_completion cfe4f5
set -g fish_pager_color_description 6f8faf
# <<< FISH-COLORS
