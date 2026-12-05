# pairwise-comment-thread

## 领域

应用开发

## 主题

评论树折叠与加载

## 说明

缩进按层级计算、插入按父节点定位、请求按代次去重。

## 目录

- `web/__init__.py`
- `web/commenttree.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_commenttree.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
