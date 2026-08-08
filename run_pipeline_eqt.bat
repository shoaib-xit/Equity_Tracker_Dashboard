@echo off
cd /d "E:\Shoaib\ILM\Duniya\Python\EquityTracker"
call venv\Scripts\activate
python src/etl_pipeline.py
exit