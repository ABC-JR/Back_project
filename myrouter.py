
from fastapi import  APIRouter

from repository import TaskRepository
from schema import STask

router = APIRouter(
    prefix="/tasks",
)



@router.get("")
async def get_tasks():
    result = await TaskRepository.get_ALL()

    return {
        'data': result,
    }



@router.post("")
async def post_task(task:STask):
    await TaskRepository.add_one(task)
    return {'status': 'ok'}




