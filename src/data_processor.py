"""
数据处理工具模块
"""


class DataProcessor:
    """数据处理器类"""
    
    def __init__(self):
        self.data_cache = {}
    
    def process_list(self, data_list):
        """
        处理列表数据
        :param data_list: 输入列表
        :return: 处理后的列表
        """
        if not isinstance(data_list, list):
            raise TypeError("输入必须是列表类型")
        
        if not data_list:
            return []
        
        # 过滤出数字类型
        numbers = [x for x in data_list if isinstance(x, (int, float))]
        
        if not numbers:
            return []
        
        # 计算统计信息
        result = {
            'count': len(numbers),
            'sum': sum(numbers),
            'average': sum(numbers) / len(numbers),
            'max': max(numbers),
            'min': min(numbers)
        }
        
        return result
    
    def filter_data(self, data, condition):
        """
        根据条件过滤数据
        :param data: 输入数据
        :param condition: 过滤条件函数
        :return: 过滤后的数据
        """
        if not callable(condition):
            raise ValueError("条件必须是可调用的函数")
        
        try:
            return [item for item in data if condition(item)]
        except Exception as e:
            raise RuntimeError(f"过滤过程中发生错误: {str(e)}")
    
    def cache_data(self, key, value):
        """
        缓存数据
        :param key: 缓存键
        :param value: 缓存值
        """
        if not isinstance(key, str):
            raise TypeError("缓存键必须是字符串")
        
        self.data_cache[key] = value
    
    def get_cached_data(self, key):
        """
        获取缓存数据
        :param key: 缓存键
        :return: 缓存的值，不存在返回None
        """
        return self.data_cache.get(key)
    
    def clear_cache(self):
        """清空缓存"""
        self.data_cache.clear()
    
    def transform_data(self, data, transformer):
        """
        转换数据 - 这个方法没有测试覆盖
        :param data: 输入数据
        :param transformer: 转换函数
        :return: 转换后的数据
        """
        if not callable(transformer):
            raise ValueError("转换器必须是可调用的函数")
        
        try:
            if isinstance(data, list):
                return [transformer(item) for item in data]
            else:
                return transformer(data)
        except Exception as e:
            raise RuntimeError(f"数据转换失败: {str(e)}")
    
    def validate_data_format(self, data, schema):
        """
        验证数据格式 - 部分测试覆盖
        :param data: 要验证的数据
        :param schema: 数据模式
        :return: 验证结果
        """
        if not isinstance(schema, dict):
            return False
        
        if not isinstance(data, dict):
            return False
        
        # 检查必需字段
        required_fields = schema.get('required', [])
        for field in required_fields:
            if field not in data:
                return False
        
        # 检查字段类型
        field_types = schema.get('types', {})
        for field, expected_type in field_types.items():
            if field in data and not isinstance(data[field], expected_type):
                return False
        
        return True
