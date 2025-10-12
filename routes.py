from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.get('/tasks/id')
async def get_tasks_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_tasks_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tasks/id/')
async def put_tasks_id(raw_data: schemas.PutTasksId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_tasks_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tasks/id')
async def delete_tasks_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_tasks_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tasks/')
async def get_tasks(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_tasks(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id')
async def get_users_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_users_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tasks/')
async def post_tasks(raw_data: schemas.PostTasks, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_tasks(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id')
async def delete_users_id(id: int, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.delete_users_id(db, resources, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_users(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.put_users_id(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_users(db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/file-upload')
async def post_file_upload(shivam_file: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_file_upload(db, resources, shivam_file)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

