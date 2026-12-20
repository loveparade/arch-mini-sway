# Arch + Sway 桌面主题系统（Mac mini 2014）

一套跑在 **2014 款 Mac mini（i5-4278U / 8GB / 5400 转机械盘）** 上的 Arch Linux + Sway 桌面配置，
包含两套可一键切换的配色主题，以及壁纸取色、字体、亮度/色温等配套脚本。

## 硬件与系统

| 项目 | 内容 |
|---|---|
| 机型 | Macmini7,1（Late 2014） |
| 显示 | 3840×2160 @30Hz，scale 1.5 → 逻辑 2560×1440 |
| 桌面 | Sway (Wayland) + waybar + foot + wofi + mako + swaylock |
| 输入法 | fcitx5 + 拼音 |
| 音频 | EDIFIER M16 Pro USB DAC（pipewire 默认输出） |
| 色温 | gammastep（wayland 后端，白天 6000K / 夜间 3300K） |
| 代理 | ninjadesktop-lite（本机 127.0.0.1:7897） |

## 主题系统

```
~/.config/theme-presets/
├── coral/      暖光珊瑚  #e08b74（基于壁纸珊瑚色）
│   ├── waybar-style.css    waybar 样式
│   ├── wofi-style.css      wofi 样式
│   ├── wofi-config          wofi 尺寸/行为
│   ├── sway-theme          窗口边框配色 + 间隙
│   ├── foot-colors.ini     foot [colors-dark] 段
│   ├── mako-config         通知样式
│   ├── swaylock-config     锁屏样式
│   ├── fonts.conf          该主题的字体设定
│   └── fish-colors.fish    fish shell 配色（26 个颜色变量）
└── deepsea/    深海鲸    #5eacd8（基于壁纸水体色）
    └── （同上 8 个文件）
```

切换：

```bash
switch-theme coral      # 暖光珊瑚
switch-theme deepsea    # 深海鲸
```

脚本会自动：拷贝样式 → 套用字体 → 替换 sway 主题块 → 替换 foot 配色 → 重载 sway → 重启 waybar / mako。

## 启动器与常用应用

`wofi-favorites` 取代 `wofi --show drun`，只列出常用应用并显示图标：

- 收藏列表：`~/.config/wofi/favorites`（每行一个 `.desktop` 文件 basename）
- wofi 用 `img:<图标路径>:text:<应用名>` 语法显示图标，需 `--allow-images --parse-search`
- 增删应用只需编辑 favorites 文件

## 配色来源

两套主色都是从壁纸实际像素取样得到的：

| 用途 | deepsea | coral |
|---|---|---|
| 主点缀 | `#5eacd8` 气泡青 | `#e08b74` 珊瑚橙 |
| 状态栏底 | `rgba(6,38,64,0.78)` | `rgba(8,28,46,0.62)` |
| 文字 | `#cfe4f5` | `#f0e2dc` |
| 窗口边框（聚焦） | `#5eacd8` | `#e08b74` |

## 脚本

| 脚本 | 用途 |
|---|---|
| `switch-theme` | 一键切换全部 7 个部件（含字体） |
| `apply_theme.py` | 更新 sway 主题块 + foot 配色块 |
| `apply_fonts.py` | 更新 waybar 字体 + foot 字体字号 |
| `apply_fish_colors.py` | 把预设的 fish 配色写入 `config.fish` 标记块 |
| `restart-waybar` | 带 SWAYSOCK 的安全重启 |
| `brightness` | DDC/CI 调显示器亮度（需 ddcutil） |
| `nightmode` | 输出当前色温状态（供 waybar custom 模块用） |
| `display-mode` | 输出当前显示模式（供 waybar custom 模块用） |
| `bluetooth-connect` | wofi 蓝牙设备菜单（键盘操作；`Super+Shift+B`） |
| `wofi-favorites` | wofi 常用应用启动器（带图标，读 `~/.config/wofi/favorites`） |
| `vnc-macbook` | 用 Remmina 连接 MacBook 屏幕共享（`Super+Shift+M`） |

## fish shell

交互式 shell 自动切换到 fish（`~/.bashrc` 末尾判断，tty1 留给 sway 自启动）：

```bash
if command -v fish >/dev/null 2>&1 && [ "$(tty)" != "/dev/tty1" ]; then
    exec fish
fi
```

启用后登录 shell 仍是 bash（保证 sway 能起来），终端里则是 fish。

**插件**（fisher 管理）：

| 插件 | 作用 |
|---|---|
| `jorgebucaran/autopair.fish` | 括号引号自动配对 |
| `franciscolourenco/done` | 长命令（>8s）结束弹 mako 通知 |
| `jethrokuan/z` | 目录跳转 `z Downloads` |

**配色随主题切换**：每个预设目录的 `fish-colors.fish` 会被写入 `~/.config/fish/config.fish`
中 `# >>> FISH-COLORS` 标记块，`switch-theme` 时自动替换。

fish 不读 `/etc/profile.d`，所以代理和 PATH 在 `~/.config/fish/config.fish` 里单独配置。

## waybar 模块

```
[工作区] [窗口标题]           ...  [mpris] [BT] [VOL] [WIFI] [CPU] [MEM] [NIGHT] [时钟] [托盘]
```

数值模块（VOL/CPU/MEM/NIGHT）用等宽字体 + fmt 补位（`{usage:>3}`），
解决数值位数变化导致模块宽度抖动的问题。

## 快捷键

| 按键 | 作用 |
|---|---|
| `Super+Return` | 终端 foot |
| `Super+d` | wofi 启动器 |
| `Super+[` / `]` | 音量 −5% / +5% |
| `Super+\` | 静音 |
| `Super+,` `.` `/` | 上一首 / 播放暂停 / 下一首 |
| `Super+Shift+[` / `]` | 亮度 −5% / +5% |
| `Super+Shift+N` | 切换色温开关 |
| `Super+Escape` | 锁屏 |
| `Super+Shift+s` | 区域截图到剪贴板 |
| `Super+Shift+B` | 蓝牙设备连接菜单（wofi） |
| `Super+Shift+M` | VNC 连接 MacBook |

## 完整配置

`configs/` 下是实际在用的主配置文件，可直接参考或替换：

| 文件 | 说明 |
|---|---|
| `configs/sway/config` | Sway 主配置（含 THEME-BLOCK 标记块） |
| `configs/waybar/config` | waybar 模块布局（JSON） |
| `configs/foot/foot.ini` | foot 终端（含 FOOT-COLORS 标记块） |
| `configs/fish/config.fish` | fish 基础配置（代理 / PATH / FISH-COLORS 块） |
| `configs/fish/fish_prompt.fish` | 自定义 prompt（用户名 / 路径 / ⎇ 分支 / ➜） |
| `configs/bashrc-snippet.sh` | `.bashrc` 里切换到 fish 的片段 |

> **关于敏感信息**：仓库里**不包含** VPN 凭据、`~/.config/wayvnc/config`（含密码）、
> SSH 私钥等任何机密内容。所有配置文件在提交前都做过关键字扫描。

## 依赖

```bash
pacman -S --needed waybar wofi foot mako swaylock \
  inter-font ttf-sarasa-gothic ttf-jetbrains-mono \
  gammastep ddcutil fcitx5 fcitx5-chinese-addons libnotify
```

## 部署

把 `themes/` 放到 `~/.config/theme-presets/`，`scripts/` 里的可执行文件放到 `~/.local/bin/`，
确保 `~/.config/sway/config` 里存在 `# >>> THEME-BLOCK` 与 `~/.config/foot/foot.ini` 里存在
`# >>> FOOT-COLORS` 两个标记块即可。

## 说明

- 壁纸未包含在本仓库中（第三方二创作品）。
- 所有配置均不含密钥、令牌或账号信息。
