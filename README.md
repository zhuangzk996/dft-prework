# DFT 课前预习实验室

把固态电解质 Li₃OCl 中的同一个锂原子向上、向下各移动 0.03 Å，为什么两帧能量几乎相等，力却指向相反方向？从三个计算构型出发，用四节约 40 分钟的互动实验认识周期边界、能量与力、电子基态和布里渊区采样。[进入课程](https://zhuangzk996.github.io/dft-prework/)

在 k 点计算器里切换 Γ 中心与 Monkhorst–Pack 网格，点选一个采样点，查看等价点和积分权重。还可以用课堂设置复现 ABACUS 怎样把 216 个点约化为 112 个代表点。[打开 k 点计算器](https://zhuangzk996.github.io/dft-prework/#kgrid)

## 学员使用

- **阅读和操作图形**　在线打开课程首页，或解压后用浏览器打开 `index.html`。图形已嵌入页面，可以离线拖动、切换和比较。
- **修改 Python**　点击首页的“运行 Python”。本地文件打开的首页会跳转到线上实验室。首次启动需要联网，浏览器会从 jsDelivr 加载 Pyodide。在 JupyterLab 中先运行全部单元格，再修改一个参数，按 **Shift + Enter** 重新运行该单元格。可通过文件菜单下载修改后的副本。
- **在自己的 Jupyter 中练习**　从首页下载 `dft-prework.ipynb`，或使用压缩包中的同名文件。用 JupyterLab 或 Jupyter Notebook 打开文件。如提示选择内核，选本机的 Python 3，然后运行全部单元格。图形随文件提供。

## 本地构建

使用 Python 3.12，在解压后的项目根目录打开终端。可先建立并激活虚拟环境，然后执行

```sh
python -m pip install -r requirements.txt
python render_reader.py
python build_lite.py --site _site
python -m http.server 8768 --bind 127.0.0.1 --directory _site
```

在浏览器中打开[本地课程首页](http://127.0.0.1:8768/)。从这个地址点击“运行 Python”会进入刚构建的本地 JupyterLite。源码包中的 `index.html` 已可直接阅读，构建命令会生成包含 JupyterLite 的完整站点。

课程正文、练习和已保存的图形输出位于 `dft-prework.ipynb`。修改后先在 Jupyter 中运行全部单元格并保存，再运行上述两个构建脚本。`reader-template.html` 控制首页样式和导航。
