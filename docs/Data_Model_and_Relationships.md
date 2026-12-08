# GlobalLockSummary 统一数据模型与实体关系架构 (Data Model & Relationships)

## 1. 核心实体定义表

| 实体名称 | 实体唯一主键 | 承载文件位置 | 关键属性 | 关系说明 |
| :--- | :--- | :--- | :--- | :--- |
| **Lock Model** | `lock_model_id` | `gallery.json` | 区域代码、大类、尺寸、照片类型 | 核心连接主键，1:N 关联测试与转接件 |
| **Lock Family** | `lock_family_id` | `lock-families/*.json` | 官方标准、典型 Backset、阻力范围 | 锁具分类法顶级父节点 (17 个锁族) |
| **Competitor Product**| `product_id` | `competitors.json` | 标称扭矩、电机类型、供电方案 | 12 款主流竞品标杆 |
| **Hardware Adapter** | `adapter_id` | `adapters-bom.json` | 接口类型、材质、制造工艺 | 12 款机械改装转接件 |
| **Field Case** | `case_id` | `installation-cases.json` | 卡阻模式、解决方案、现场实录图 | 41 篇一线现场工单分析 |
| **Source Citation** | `source_id` | `sources.json` | 来源级别、URL、出版年份 | 四级来源认证凭据 |
| **Image Asset** | `asset_id` | `image_sources.json` | 许可状态、作者、图片类型 | 严格区分实物照片与自绘示意图 |
