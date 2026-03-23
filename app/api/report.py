import asyncio
from pathlib import Path

from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from fastapi.responses import FileResponse
from fastapi.concurrency import run_in_threadpool

from app.services.report_service import process_file

router = APIRouter()

_EXPORT_SEMAPHORE = asyncio.Semaphore(2)


@router.post("/public/report/export")
async def export_report(background_tasks: BackgroundTasks, file: UploadFile = File(...)) -> FileResponse:
    """Принимает текстовый файл, строит xlsx-отчёт и возвращает его клиенту."""
    async with _EXPORT_SEMAPHORE:
        path_report_file = await run_in_threadpool(process_file, file)

    background_tasks.add_task(Path.unlink, path_report_file)
    return FileResponse(path_report_file, filename="report.xlsx")
