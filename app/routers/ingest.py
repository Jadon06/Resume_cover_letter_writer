from fastapi import Response, status, HTTPException, APIRouter
from ..schema import upload_data
from databricks.sdk import WorkspaceClient

router = APIRouter(
    prefix = "/ingest",
    tags=["ingest"]
)

w = WorkspaceClient(
    host="https://databricks.com",
    auth_type="external-browser"
)

# sends data to databricks pipeline
@router.post("/", status_code=status.HTTP_201_CREATED)
def send_data(data: upload_data):
    return