vim [filename]
i 	光标前插入问文本
o  	当前行下面插入一行
dd	删除当前行
yy	当前行内容放入缓冲区（复制）
n+yy    连同当前下n行放入缓冲区（多行复制）
p       缓冲区内容放入当前文本中（粘贴）
u	撤销上一个操作
r	替换当前字符，关键字高亮（按n键在结果中切换）
/	查找关键字
EX模式按：
:w	保存当前修改，
:q	退出
:q!	强制退出，不保存修改
:x	保存并退出（:wq,等他）
:set nu 显示行号
:sh	切换到命令行，ctrl+d切换回vim

yum install software-name
yum remove software-name
yum update software-name


yum groupinstall “X Window System”

yum grouplist


建立软链接：ln -s /usr/local/node-v4.2.6-linux-x86/bin/node /usr/local/bin/node

解释：将/usr/local/node-v4.2.6-linux-x86/bin/下的node映射到/usr/local/bin/下的node

删除软链接：rm -rf /usr/bin/node
-
/usr/bin/python2.6

./configure --prefix=/usr/local/python/python3

ln -s /usr/local/python36/bin/python3.6 /usr/bin/python

ln -s /usr/local/python/python3/bin/python3.6 /usr/bin/python
ln -s /usr/local/python/python3/bin/pip3.6 /usr/bin/pip

/usr/local/python/python3/lib/python3.6/sqlite3


./configure --enable-loadable-sqlite-extensions --prefix=/home/sqlite3forpy3


环境变量设置：
方法三（对所有系统用户生效，永久生效）

修改 /etc/profile 文件，在文件末尾加上如下两行代码 
PATH=$PATH:/usr/local/python/python3/bin
export PATH

最后执行命令 source /etc/profile 或执行点命令 ./profile 使其修改生效。