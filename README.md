# 成都教科院附属学校东区 · Blender 校园重建

四川省成都市高新区天府四街 1717 号，成都市教育科学研究院附属学校东区（成都市天府实验学校）。

![东区全景](renders/02.png)

## 工程与预览

- 用 Blender 5.2 打开 [校园工程](天府四街1717号_教科院附校东区.blend)。建筑、道路、运动区和植被按集合组织，材质和题字随工程保存。
- 工程默认选用 08 号漫游相机，时间轴长 33 秒，可用空格播放。九个固定机位见 [正门](renders/01.png)、[全景](renders/02.png)、[校名石](renders/03.png)、[银杏前庭](renders/04.png)、[体育馆看台](renders/05.png)、[总平面](renders/06.png)、[西院](renders/07.png)、[西侧航拍](renders/09.png)、[钟楼](renders/10.png)。
- [参考资料](参考资料.md)列出公开照片、航拍与卫星影像，以及各资料对应的建模部位。

这是基于公开资料的校园室外重建。缺少实景覆盖的背立面、屋顶设备、植被和周边楼群按影像估算，体育馆屋顶保留了四组字牌支架，文字留空。

## 从脚本重建

在 Windows 中从仓库根目录使用 Blender 5.2 运行下列命令。脚本用到 Windows 自带字体，已保存的工程可直接打开。

```powershell
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --factory-startup --python-exit-code 1 --python source/main.py -- save all
```
