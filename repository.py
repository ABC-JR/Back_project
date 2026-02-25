from database import new_session, Task_table

from sqlalchemy import select

from schema import StaskAdd  , STask


class TaskRepository:
    @classmethod
    async def add_one(cls , data:StaskAdd):
        async with new_session() as session:
            task_dict = data.model_dump()
            task = Task_table(**task_dict)

            session.add(task)
            await session.flush()
            await session.commit()
            return  task.id
    @classmethod
    async def get_ALL(cls):
        async with new_session() as session:
            query = select(Task_table)
            result = await session.execute(query)
            task_model  = result.scalars().all()
            task_schema = [STask.model_validate(task_model) for task_model in task_model]
            return task_schema

