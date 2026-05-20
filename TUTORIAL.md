# Git 完全入门教程 —— 以 Python 计算器项目为例

本教程通过一个逐步演进的 Python 计算器项目，演示 Git 版本控制的核心操作。

## 项目概览

```
calculator.py      # 主程序：交互式命令行计算器
math_ops.py        # 工具模块：数学运算函数
```

功能演进路线：
加减乘除 → 乘方/取模/开方/对数 → 计算历史记录 → 记忆功能

---

## 1. 设置与配置：init, clone, config

### git init — 初始化仓库

```bash
git init          # 把当前目录变成 Git 仓库，创建 .git 隐藏目录
```

- 只需要执行一次
- 之后当前目录的所有改动都能被 Git 追踪

### git config — 查看和设置配置

```bash
git config --list         # 查看当前仓库的所有配置
git config --global user.name "Your Name"   # 设置全局用户名
git config --global user.email "you@example.com"  # 设置全局邮箱
```

配置级别：
| 级别 | 作用范围 | 配置文件位置 |
|:--|:--|:--|
| `--local` | 当前仓库 | `.git/config` |
| `--global` | 当前用户 | `~/.gitconfig` |
| `--system` | 整个系统 | `/etc/gitconfig` |

### git clone — 克隆远程仓库

```bash
git clone <url> [目录名]    # 把远程仓库完整复制到本地
```

克隆会做三件事：
1. 下载所有文件
2. 下载完整提交历史
3. 自动把远程仓库设为 `origin`

### 本项目对应操作

```bash
mkdir calculator && cd calculator
git init
git config --local user.name "Lzy"
git remote add origin git@github.com:RedTarot/cctest.git
```

> 实际上本仓库在创建计算器之前已经初始化，所以本篇没有实际执行 `git init`。

---

## 2. 提交更改：status, add, rm, mv, commit, reset

### git status — 查看工作区状态

```bash
git status           # 显示哪些文件被修改/暂存/未跟踪
git status --short   # 紧凑模式
```

文件在 Git 中的三种状态：

```
工作区（Working）  ──git add──▶  暂存区（Staging）  ──git commit──▶  仓库（Repository）
      ↑                                                                 │
      └──────────────────── git checkout / git restore ──────────────────┘
```

### git add — 将文件加入暂存区

```bash
git add calculator.py          # 暂存单个文件
git add calculator.py utils.py # 暂存多个文件
git add .                      # 暂存所有改动（谨慎使用）
```

### git commit — 提交到本地仓库

```bash
git commit -m "feat: 创建基础计算器，支持加减乘除"
```

**提交信息规范**（约定俗成）：
| 前缀 | 含义 | 示例 |
|:--|:--|:--|
| `feat:` | 新功能 | `feat: 添加开方运算` |
| `fix:` | 修 bug | `fix: 修复除零错误` |
| `refactor:` | 重构代码 | `refactor: 提取函数到 utils.py` |
| `chore:` | 杂项 | `chore: 重命名文件` |
| `merge:` | 合并分支 | `merge: 合并 feature-history` |

### 本项目第一阶段操作

```bash
# 创建 calculator.py 后
git status                          # 看到 "Untracked files: calculator.py"
git add calculator.py               # 加入暂存区
git status                          # 看到 "new file: calculator.py" (绿色)
git commit -m "feat: 创建基础计算器，支持加减乘除"
```

### git rm — 删除文件

```bash
git rm joke.txt          # 删除文件并自动暂存删除操作
```

对比：
```bash
rm joke.txt && git add joke.txt     # 手动删+暂存（效果相同但多一步）
git rm joke.txt                     # 一步完成（推荐）
```

### git mv — 重命名文件

```bash
git mv utils.py math_ops.py        # 重命名并自动暂存
```

对比：
```bash
mv utils.py math_ops.py && git add utils.py math_ops.py  # 手动操作
git mv utils.py math_ops.py                              # 一步完成（推荐）
```

### git reset — 撤销提交

三种模式的区别：

| 模式 | 提交 | 暂存区 | 工作区 | 使用场景 |
|:--|:--|:--|:--|:--|
| `--soft` | 撤销 | ✅ 保留 | ✅ 保留 | "提交早了，还想改改再提交" |
| `--mixed`(默认) | 撤销 | ❌ 清空 | ✅ 保留 | "提交错了，重新组织" |
| `--hard` | 撤销 | ❌ 清空 | ❌ 删除 | "全不要了，回到之前" |

```bash
git reset --soft HEAD~1    # 撤销最近一次提交，改动留在暂存区
git reset --mixed HEAD~1   # 撤销提交 + 取消暂存，改动还在工作区
git reset --hard HEAD~1    # 彻底丢弃最近一次提交和所有改动
```

> `HEAD~1` 表示"HEAD 的前一个提交"，`HEAD~2` 表示前两个，以此类推。

### 本项目对应操作

```bash
# 故意提交有 bug 的对数函数
git add math_ops.py && git commit -m "feat: 添加对数函数(有bug-未校验负数)"

# 撤销提交但保留改动
git reset --soft HEAD~1
# → 提交消失，math_ops.py 的改动仍在暂存区

# 修复 bug 后重新提交
git add math_ops.py && git commit -m "feat: 添加对数函数(已加输入校验)"

# --hard 演示：创建一个临时提交然后彻底销毁
echo "临时文件" > temp_junk.txt
git add temp_junk.txt && git commit -m "temp: 临时文件"
git reset --hard HEAD~1
# → 提交消失，temp_junk.txt 文件也消失了
```

---

## 3. 查看和比较：log, diff, show

### git diff — 查看差异

```bash
git diff                # 工作区 vs 暂存区（还没 add 的改动）
git diff --staged       # 暂存区 vs 最新提交（add 了但没 commit 的）
git diff HEAD~1         # 工作区 vs 前一个提交
git diff master..dev    # 两个分支之间的差异
```

输出解读：
- 以 `+` 开头的绿色行 = 新增的行
- 以 `-` 开头的红色行 = 删除的行
- `@@ -22,3 +24,5 @@` = 旧文件第 22 行起 3 行 → 新文件第 24 行起 5 行

### git log — 查看提交历史

```bash
git log                 # 完整历史
git log --oneline       # 紧凑版（一行一个提交）
git log --oneline --graph  # 带分支图
git log --oneline -5    # 只看最近 5 条
git log --author="Lzy"  # 按作者筛选
```

### git show — 查看某次提交的详情

```bash
git show d6031d6           # 查看指定提交（含完整 diff）
git show --stat d6031d6    # 只看这次提交改了哪些文件
git show HEAD              # 查看最新提交
```

### 本项目对应操作

```bash
# 添加乘方/开方/取模后，查看改动
git diff
# → 显示所有 + (新增) 和 - (删除) 的行

# 查看提交历史
git log --oneline --graph
# * d6031d6 feat: 添加乘方(**)、取模(%)、开方(sqrt)功能
# * 065388e feat: 创建基础计算器，支持加减乘除
# * aa50311 第一次提交: 添加joke文件

# 查看某次提交的具体内容
git show --stat d6031d6
```

---

## 4. 分支管理：branch, checkout, merge

分支让你可以并行开发不同功能，互不干扰。

### git branch — 查看/创建/删除分支

```bash
git branch              # 列出本地分支（* 标记当前）
git branch -a           # 列出所有分支（含远程）
git branch <name>       # 创建分支（不切换）
git branch -d <name>    # 删除已合并的分支
git branch -D <name>    # 强制删除分支
```

### git checkout — 切换分支

```bash
git checkout -b feature-history    # 创建并切换到新分支（= branch + checkout）
git checkout master                # 切换回 master
git checkout -                     # 切回上一个分支
```

### git merge — 合并分支

```bash
git merge feature-history    # 把 feature-history 合并到当前分支
```

**合并冲突**：当两个分支修改了同一个文件的同一位置时，Git 无法自动合并，需要手动解决。

冲突标记：
```
<<<<<<< HEAD
当前分支的版本
=======
被合并分支的版本
>>>>>>> feature-history
```

解决步骤：
1. 编辑文件，删除冲突标记，保留正确的内容
2. `git add <file>` 标记为已解决
3. `git commit` 完成合并

### 本项目对应操作

```bash
# 创建 feature-history 分支开发历史记录功能
git checkout -b feature-history
# 在 calculator.py 中添加 history 列表、history/clear 命令

git commit -m "feat: 添加计算历史记录功能和log运算"

# 切回 master 也做一些修改（添加对数运算支持）
git checkout master
git commit -m "feat: 在主界面添加对数运算支持"

# 合并 feature-history 到 master
git merge feature-history
# → CONFLICT! 两个分支都改了 calculator.py

# 手动解决冲突后
git add calculator.py
git commit -m "merge: 合并 feature-history (历史记录+对数)"

# 查看分支图
git log --oneline --graph
# *   461c633 merge: 合并 feature-history
# |\
# | * c58df51 feat: 添加计算历史记录功能和log运算
# * | 7c8d996 feat: 在主界面添加对数运算支持
# |/
# * 574fa0f feat: 添加对数函数
```

---

## 5. 远程仓库：remote, fetch, pull, push

### git remote — 管理远程连接

```bash
git remote -v                 # 查看所有远程仓库
git remote add origin <url>   # 添加远程仓库（别名 origin）
git remote remove origin      # 删除远程仓库
```

### git push — 推送到远程

```bash
git push origin master        # 推送 master 到 origin
git push -u origin master     # 推送并设置上游（之后只需 git push）
git push                      # 推送当前分支（需要已设置上游）
```

### git fetch — 下载远程更新（不合并）

```bash
git fetch                      # 下载所有远程更新
git fetch origin               # 只下载 origin
```

### git pull — 下载并合并

```bash
git pull              # = git fetch + git merge
git pull --rebase     # = git fetch + git rebase (更干净的提交历史)
```

`fetch` vs `pull`：

```
远程 GitHub ──git fetch──▶ origin/master (本地远程引用) ──git merge──▶ master (本地分支)
            ────────────── git pull (一步到位) ───────────────────────▶ master (本地分支)
```

### 本项目对应操作

```bash
# 配置远程（项目早期已完成）
git remote add origin git@github.com:RedTarot/cctest.git

# 推送本地所有提交到 GitHub
git push origin master

# 从另一个位置克隆
git clone git@github.com:RedTarot/cctest.git /e/cctest-clone

# 在原仓库做新提交并推送
git add calculator.py && git commit -m "chore: 版本号升级到 v3.0"
git push origin master

# 在克隆仓库中拉取更新
cd /e/cctest-clone
git fetch                   # 只下载，不合并
git log origin/master       # 可以看到远程有新提交，但本地还没更新
git pull                    # 下载+合并
```

---

## 6. 临时提交：stash

当你工作到一半，需要紧急切换到别的分支时：

```bash
git stash save "描述"    # 暂存当前所有改动
git stash list            # 查看 stash 栈
git stash pop             # 恢复最近的 stash 并从栈中删除
git stash apply           # 恢复但不删除 stash
git stash drop            # 丢弃最近一个 stash
```

### 典型使用场景

```
工作到一半 → git stash → 切分支修 bug → 切回来 → git stash pop → 继续工作
```

### 本项目对应操作

```bash
# 正在给 calculator.py 加记忆功能（还没做完）
# 突然需要修一个 bug

git stash save "WIP: 添加记忆功能 M+/MR/MC"
# → 工作区恢复干净

# 创建 hotfix 分支修 bug
git checkout -b hotfix-better-error
# 修改 calculator.py 的错误提示
git add calculator.py && git commit -m "hotfix: 改进错误提示信息"

# 合并回 master
git checkout master && git merge hotfix-better-error

# 恢复之前未完成的工作
git stash pop
# → 之前的改动回来了，继续完成记忆功能

git add calculator.py && git commit -m "feat: 添加记忆功能 M+/MR/MC"
```

---

## 7. GitHub 协作：fork, pull request, 代码审查

这些操作主要发生在 GitHub 网页端。

### Fork — 复刻仓库

在别人的 GitHub 仓库页面点击 "Fork" 按钮，把仓库复制到你自己的账号下。之后你可以自由修改自己的 fork，不影响原仓库。

```
原仓库: github.com/author/project
          ↓ Fork
你的仓库: github.com/you/project
```

### Pull Request (PR) — 请求合并

1. 在你的 fork 中修改代码，推送到 GitHub
2. 点击 "New pull request" 按钮
3. 选择"从 you/project 的 dev 分支 → author/project 的 main 分支"
4. 写 PR 标题和描述，说明改了什么、为什么
5. 提交等待审查

### Code Review — 代码审查

原仓库维护者会：
- 逐行查看你的代码改动
- 提出修改建议（Comment / Request changes）
- 讨论设计决策
- 最终 Approve 或 Request changes

### 实际工作流

```
1. Fork 原仓库到自己的 GitHub
2. git clone git@github.com:你/fork.git
3. 修改代码 → add → commit → push
4. 在 GitHub 上创建 Pull Request
5. 等待审查，根据意见修改
6. PR 被合并 → 完成!
```

---

## 命令速查表

| 命令 | 作用 | 阶段 |
|:--|:--|:--|
| `git init` | 初始化仓库 | 1 |
| `git clone <url>` | 克隆远程仓库 | 7 |
| `git config --list` | 查看配置 | 1 |
| `git status` | 查看工作区状态 | 2 |
| `git add <file>` | 暂存文件 | 2 |
| `git rm <file>` | 删除文件并暂存 | 3 |
| `git mv <old> <new>` | 重命名文件并暂存 | 3 |
| `git commit -m "..."` | 提交到本地仓库 | 2 |
| `git reset --soft/mixed/hard HEAD~1` | 撤销提交 | 4 |
| `git log --oneline --graph` | 查看提交历史 | 3 |
| `git diff` | 查看未暂存的改动 | 3 |
| `git show <commit>` | 查看某次提交详情 | 3 |
| `git branch -a` | 列出所有分支 | 5 |
| `git checkout -b <name>` | 创建并切换分支 | 5 |
| `git merge <branch>` | 合并分支 | 5 |
| `git stash save "..."` | 暂存改动 | 6 |
| `git stash pop` | 恢复暂存 | 6 |
| `git remote -v` | 查看远程仓库 | 7 |
| `git push` | 推送到远程 | 7 |
| `git fetch` | 下载远程更新 | 7 |
| `git pull` | 下载并合并 | 7 |

---

## 提交历史总览

```
*   461c633 merge: 合并 feature-history (历史记录+对数)
|\
| * c58df51 feat: 添加计算历史记录功能和log运算        ← feature-history 分支
* | 7c8d996 feat: 在主界面添加对数运算支持              ← master 同时修改
|/
* 574fa0f feat: 添加对数函数(已加输入校验)
* 90bbc76 chore: 重命名 utils→math_ops, 删除 joke.txt   ← git mv + git rm
* 44a36c6 refactor: 将计算函数提取到 utils.py 模块
* d6031d6 feat: 添加乘方(**)、取模(%)、开方(sqrt)功能
* 065388e feat: 创建基础计算器，支持加减乘除
* aa50311 第一次提交: 添加joke文件
```
