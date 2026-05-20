import pytest

from src.sdk.decorators import task


class TestTaskDecorator:
    def test_task_rejects_zero_timeout(self):
        with pytest.raises(ValueError, match="positive"):
            task(timeout=0)

    def test_task_rejects_negative_timeout(self):
        with pytest.raises(ValueError, match="positive"):
            task(timeout=-1)

    def test_task_accepts_positive_timeout(self):
        @task(timeout=1)
        async def example_task():
            return "done"

        assert example_task.__task_config__["timeout"] == 1
