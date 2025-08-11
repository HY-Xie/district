### 区域插件
独立的地区管理插件，支持区域的CRUD操作。  
## 使用说明
直接导入plugin目录，执行一下命令更新数据库:  
```shell
cd backend
alembic revision --autogenerate
alembic upgrade head
```
> 数据库中直接使用地区编码作为主键ID(str),不区分自增主键ID与雪花ID，MySQL | PostgreSQL均可使用。


