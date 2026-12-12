# 追加到 ~/.bashrc 末尾
# 交互式 shell 自动切换到 fish（tty1 留给 sway 自启动）
if command -v fish >/dev/null 2>&1 && [ "$(tty)" != "/dev/tty1" ]; then
    exec fish
fi
