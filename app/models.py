from pydantic import BaseModel, Field

class TaskCompletionMetrics(BaseModel):
    """Model representing task completion metrics."""
    
    total_tasks: int = Field(..., ge=0, description="Total number of tasks")
    completed_tasks: int = Field(..., ge=0, description="Number of completed tasks")
    completion_percentage: float = Field(..., ge=0, le=100, description="Completion percentage (0-100)")
    pending_tasks: int = Field(..., ge=0, description="Number of pending tasks")
    
    class Config:
        json_schema_extra = {
            "example": {
                "total_tasks": 10,
                "completed_tasks": 7,
                "completion_percentage": 70.0,
                "pending_tasks": 3,
            }
        }