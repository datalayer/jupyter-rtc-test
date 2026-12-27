# Develop

You need [conda](https://docs.conda.io/en/latest/conda.html) up-and-running on your machine.

Clone the `jupyter-rtc-test` repository.

```bash
git clone https://github.com/datalayer/jupyter-rtc-test.git && \
  cd jupyter-rtc-test
```

If you already have created a conda/mamba environment with name `jupyter-rtc-test`, please remove it.

```bash
conda deactivate && \
  make env-rm
```

Create a new conda environment.

```bash
make env && \
  conda activate jupyter-rtc-test
```

## Install and Build

Install the JavaScript dependencies.

```bash
npm install
```

Build the JavaScript code.

```bash
npm run build
```

Install the Python package.

```bash
pip install -e .[test]
# Double check
pip list | grep rtc_test
# jupyter_rtc_test ...
```

The Loro backends need `loro`, [loro-sync](https://github.com/datalayer/loro-sync) (`loro_sync` in Python, `@datalayer/loro-sync` in TypeScript) and [nbmodel](https://github.com/datalayer/nbmodel), the notebook mapping loro-sync uses (`nbmodel` in Python, `@datalayer/nbmodel` in TypeScript). `jupyter rtc-test list` says which backends are available. The Loro backends at the `notebook` and `wire` levels need loro-sync 2.0.0 or later.

Link the JupyterLab extension for development.

```bash
jupyter labextension develop . --overwrite
# Installing: .../jupyter_rtc_test/labextension -> @datalayer/jupyter-rtc_test
# Removing: .../labextensions/@datalayer/jupyter-rtc_test
# Symlinking: .../labextensions/@datalayer/jupyter-rtc_test -> .../jupyter_rtc_test/labextension
```

Check the availability of your Jupyter extension.

```bash
jupyter labextension list
# JupyterLab v4.6.0
# .../share/jupyter/labextensions
#        jupyterlab_pygments v0.2.2 enabled  X (python, jupyterlab_pygments)
#        @datalayer/jupyter-rtc_test v0.0.2 enabled  X
jupyter server extension list
# Package jupyter_rtc_test took 0.0015s to import
#      jupyter_rtc_test 0.0.. OK
```
