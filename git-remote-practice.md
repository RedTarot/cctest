# Git 远程仓库操作记录

## 1. `git add joke.txt joke2.md` — 暂存文件

将文件从 **工作区** 添加到 **暂存区**，告诉 Git 这些文件的改动要在下一次提交中包含。

## 2. `git commit -m "第一次提交"` — 提交到本地仓库

将暂存区的内容保存到 **本地仓库**，形成一个版本快照。`-m` 后面跟的是提交信息。

## 3. `git remote add origin git@github.com:RedTarot/cctest.git` — 关联远程仓库

给本地仓库添加一个 **远程地址**，并给它起个别名 `origin`。之后 `push`/`pull` 时用 `origin` 就代表这个地址。

- `git@github.com:...` 是 SSH 方式（需要配置 SSH Key）
- `https://github.com/...` 是 HTTPS 方式（需要输入账号密码/token）

## 4. `git push -u origin master` — 推送到远程仓库

将本地 `master` 分支的提交推送到 `origin` 对应的远程仓库。

- `-u`（`--set-upstream`）：将本地 `master` 和远程 `origin/master` 绑定，之后只需 `git push` 即可，不用再指定远程和分支名。

---

## 工作流程总结

```
工作区（写代码）
   ↓ git add
暂存区（选择要提交的改动）
   ↓ git commit
本地仓库（保存版本记录）
   ↓ git push
远程仓库（GitHub，与别人共享）
```
