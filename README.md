# Camera Calibration Experiment

This workspace contains a complete solution for the camera calibration experiment in `26041616525535.pdf`.

## Files

- `camera_calibration/`: calibration logic and report/export helpers.
- `tests/`: regression tests for calibration accuracy and deliverable generation.
- `run_experiment.py`: generates JSON results, the Word report, the submission folder, and the zip package.

## Commands

Use the bundled Python runtime or any Python environment with `numpy` and `python-docx` installed.

```powershell
python run_experiment.py
python -m unittest discover -s tests -v
```
