# 文件夹整理说明

## 📁 新的文件夹结构

本目录已按文件类型重新整理，便于查看和管理：

### 🐍 python_scripts/ 
**Python脚本文件夹 (63个文件)**
- `DT-LOS21.py` - 主程序文件
- `unified_clustering_system.py` - 统一聚类系统
- `uav_cover_path_budget_penalized.py` - 无人机路径规划
- `unified_visualization_module.py` - 统一可视化模块
- 其他测试、调试、验证脚本

### 🖼️ output_images/
**输出图片文件夹 (37个文件)**
- **系统布局图**: `system_layout*.png`
- **飞行路径图**: `flight_paths*.png`, `drone_flight_path*.png`
- **AOI仿真图**: `aoi_*.png`
- **聚类分析图**: `clustering_*.png`, `layer1_*.png`
- **策略分析图**: `strategy_c_*.png`, `branch_strategy_*.png`
- **母机移位图**: `mothership_*.png`
- **动画文件**: `mothership_translation_animation.gif`

### 📄 根目录保留文件
- **日志文件**: `aoi_simulation_log.txt`, `output.txt`
- **配置文件**: `unified_clustering_*.json`
- **文档**: `terminal_analysis_report.md`
- **缓存**: `__pycache__/`

## 🚀 使用方法

### 运行主程序：
```bash
cd python_scripts
python DT-LOS21.py
```

### 查看输出图片：
所有生成的图片都在 `output_images/` 文件夹中，按功能分类命名。

### 开发和调试：
所有Python脚本在 `python_scripts/` 文件夹中，便于集中管理和版本控制。

## 📊 文件统计
- Python脚本: 63个
- 图片/动画: 37个  
- 日志/配置: 5个
- 总计: 105个文件

---
*整理完成时间: 2025年9月9日*
