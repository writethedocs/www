"""
Make a parallel build fail when one of its worker processes fails.

Sphinx reads and writes pages in worker processes when it runs with ``-j``,
as ``make html`` and Read the Docs do. Each time it hands out a batch of
pages, ``ParallelTasks.add_task`` also collects any worker that has finished.
If that worker failed, for example on an error in a page template,
``add_task`` stops the running workers and drops the error. The build carries
on without the pages those workers held, reports no warning, and exits 0.
Only a failure collected after the last batch is handed out, in ``join``,
stops the build.

This keeps the error ``add_task`` dropped and raises it, so a failed worker
stops the build whenever it is collected. Still present in Sphinx 9.2; delete
this module once Sphinx raises the error itself.
"""

from sphinx.util.parallel import ParallelTasks

_join_one = ParallelTasks._join_one
_add_task = ParallelTasks.add_task


def join_one_keeping_error(self):
    """Collect a finished worker, remembering the error if it failed."""
    try:
        return _join_one(self)
    except Exception as error:
        self._worker_error = error
        raise


def add_task_raising_error(self, task_func, arg=None, result_func=None):
    """Hand out a task, then raise the worker error Sphinx dropped, if any."""
    _add_task(self, task_func, arg, result_func)
    error = getattr(self, '_worker_error', None)
    if error is not None:
        raise error


def setup(app):
    ParallelTasks._join_one = join_one_keeping_error
    ParallelTasks.add_task = add_task_raising_error

    return {
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
