# DFT 课前预习实验室

旋转晶胞、叠加两支波，沿能量曲线移动原子。四个小实验带你熟悉密度泛函理论课上的图和公式。主线约 30–40 分钟，两处选读各约 5 分钟。[进入课程](https://zhuangzk996.github.io/dft-prework/)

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

## 发布到 GitHub Pages

1. 将解压出的文件放在仓库根目录，包括隐藏目录 `.github/workflows/`。
2. 在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**。
3. 推送到 `main` 或 `master`，或在默认分支的 **Actions → Publish DFT prework → Run workflow** 手动运行。
4. 等待 `deploy` 成功，打开该任务给出的站点地址。工作流会构建并发布 `_site/`，其中首页为 `index.html`，Python 入口为 `lite/lab/index.html?path=dft-prework.ipynb`。

若部署到另一仓库，可在 `reader-template.html` 中更新本地文件模式使用的线上实验室地址，然后重新生成 `index.html`。
