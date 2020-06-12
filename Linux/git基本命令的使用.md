初次命令时使用
1-git init

2-git add .

3-git commit -m "login and some .."

初次命令时使用（本地与远程关联）
4-git remote add origin https://github.com/wonsynpo/blog.git

5-git push  origin master

远程更新了的话，本地需要重新pull,否则无法提交更新到远程

二次更新时操作步骤
2，3，5

强制覆盖远程仓库
git push -u origin master -f