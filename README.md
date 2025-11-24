# 测试覆盖率分析示例仓库

这个仓库包含了用于测试**单元测试覆盖率分析任务**的示例代码，展现了不同覆盖率情况的测试场景。

## 📁 项目结构

```
test-coverage-repo/
├── src/                        # 源代码目录
│   ├── calculator.js          # JavaScript计算器类（覆盖率约80%）
│   ├── utils.js               # JavaScript工具函数（覆盖率约60%）
│   ├── data_processor.py      # Python数据处理器（覆盖率约75%）
│   └── string_utils.py        # Python字符串工具（覆盖率约65%）
├── __tests__/                 # JavaScript测试目录
│   ├── calculator.test.js     # 计算器测试
│   └── utils.test.js          # 工具函数测试
└── tests/                     # Python测试目录
    ├── test_data_processor.py # 数据处理器测试
    └── test_string_utils.py   # 字符串工具测试
```

## 🎯 测试覆盖情况设计

### 高覆盖率文件
- **calculator.js**: 大部分函数都有测试，但`factorial`方法完全未覆盖
- **data_processor.py**: 核心功能测试完善，`transform_data`方法未覆盖

### 中等覆盖率文件  
- **string_utils.py**: 基本功能有测试，但`reverse_words_order`和`extract_urls`未覆盖
- **utils.js**: 部分函数有测试，`generateRandomId`和`delayExecution`未覆盖

## 🔍 测试盲点示例

### JavaScript文件
- `Calculator.factorial()` - 完全无测试
- `multiply()` - 缺少类型验证测试  
- `generateRandomId()` - 完全无测试
- `delayExecution()` - 完全无测试

### Python文件
- `transform_data()` - 完全无测试
- `reverse_words_order()` - 完全无测试
- `extract_urls()` - 完全无测试
- `mask_sensitive_info()` - 电话号码遮蔽功能未测试

## 📊 预期分析结果

运行覆盖率分析应该能识别出：

1. **覆盖率统计**: 不同文件的行覆盖率和函数覆盖率
2. **测试质量评分**: A-F等级的质量评分
3. **测试盲点**: 未测试的函数和代码分支
4. **改进建议**: 具体的测试补充建议

## 🚀 使用方法

这些文件可以用于测试各种代码覆盖率分析工具，验证：
- 测试文件识别准确性
- 源码与测试文件的映射关系
- 覆盖率计算的正确性
- 测试质量评估的合理性
