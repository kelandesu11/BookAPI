import logging
import time
import uuid

from fastapi import Request


logger = logging.getLogger('book_api')


async def logging_middleware(request: Request, call_next):
    start_time = time.perf_counter()
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id

    logger.info('Incoming request', extra={
        'request_id': request_id,
        'method': request.method,
        'path': request.url.path,
    })

    response = await call_next(request)

    process_time = time.perf_counter() - start_time
    response.headers['X-Request-ID'] = request_id
    response.headers['X-Process-Time'] = f'{process_time:.6f}'

    logger.info('Completed request', extra={
        'request_id': request_id,
        'method': request.method,
        'path': request.url.path,
        'status_code': response.status_code,
        'process_time': f'{process_time:.6f}',
    })
    return response
