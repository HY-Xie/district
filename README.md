### 区域插件
独立的地区(行政区域)管理插件，支持区域的CRUD操作。  
数据库脚本中已包含中国大陆行政区域。
## 使用说明
直接导入plugin目录，执行以下命令更新数据库:  
```shell
cd backend
alembic revision --autogenerate
alembic upgrade head
```
> 数据库中直接使用地区编码作为主键ID(str),不区分自增主键ID与雪花ID，MySQL | PostgreSQL均可使用。

联系方式：xiehaoyang@ncwu.edu.cn


