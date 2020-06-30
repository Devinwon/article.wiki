<h1 style="text-align:center"> 题目：这是一篇叫你如何排版的demo</h1>     
<h3 align="center"> 目录居中实现方式一h3实现</h3> 
<h3 align="center"> 格式不能参照html单一标签多属性设置</h3> 
<center> <font size="5" > 目录居中实现方式一center</font> </center> 
<p align="center" ><font size="6"> 目录居中实现方式三P</font></p> 
<p align="center" > [toc] </p> 

<font size="5"> [toc] </font>

[toc]
## 1. 第一章
- 从无到有正文部分
- 这部分内容不缩进，会自动处理缩进
### 1.1 第一节 /
- ~~从简单到复杂，删除我~~
- **这是二级内容，如果需要的话，强调我**  
- [ ] 没有勾选  
- [x] 需要勾选
- 居中
- 居中
### 1.2 第二节  
表格的使用，宽度时自适应的,注意对齐方式的调整  
|name|age|add|
|:---:|---:|:---|
|Joe|18|US|



###Markdown 字体颜色改变

绿色字体：<font color =green>Markdown</font>
红色字体：<font color = red>Markdown</font>
蓝色字体：<font color =blue>Markdown</font>
豆沙绿字体：<font color =“#FFF">Markdown</font>
豆沙绿字体：<font color ="rgb(204,232,207)">Markdown</font>
深洋红字体：<font color ="#8B008B">Markdown</font>
海洋绿字体：<font color ="#2E8B57">Markdown</font>

###Markdown 字体大小改变
size为5：<font size = "5">Markdown</font>
size为10：<font size ="10">Markdown</font>
​
​
可以通过你所选主题的主题名.css文件中的.md-toc类修改文字大小，例如，github.css修改为:

.md-toc { 
    margin-top:20px;
    padding-bottom:20px;
    font-size: 110%;  /* 目录文字大小 */
}

