"""
数据处理器测试模块
"""

import unittest
from src.data_processor import DataProcessor


class TestDataProcessor(unittest.TestCase):
    """数据处理器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.processor = DataProcessor()
    
    def test_process_list_with_valid_data(self):
        """测试处理有效列表数据"""
        test_data = [1, 2, 3, 4, 5]
        result = self.processor.process_list(test_data)
        
        expected = {
            'count': 5,
            'sum': 15,
            'average': 3.0,
            'max': 5,
            'min': 1
        }
        
        self.assertEqual(result, expected)
    
    def test_process_list_with_mixed_data(self):
        """测试处理混合类型数据"""
        test_data = [1, 'hello', 2.5, None, 3]
        result = self.processor.process_list(test_data)
        
        expected = {
            'count': 3,
            'sum': 6.5,
            'average': 6.5 / 3,
            'max': 3,
            'min': 1
        }
        
        self.assertEqual(result, expected)
    
    def test_process_list_with_empty_list(self):
        """测试处理空列表"""
        result = self.processor.process_list([])
        self.assertEqual(result, [])
    
    def test_process_list_with_invalid_input(self):
        """测试处理无效输入"""
        with self.assertRaises(TypeError):
            self.processor.process_list("not a list")
        
        with self.assertRaises(TypeError):
            self.processor.process_list(123)
    
    def test_filter_data_with_valid_condition(self):
        """测试有效条件过滤"""
        data = [1, 2, 3, 4, 5]
        result = self.processor.filter_data(data, lambda x: x > 3)
        
        self.assertEqual(result, [4, 5])
    
    def test_filter_data_with_invalid_condition(self):
        """测试无效条件"""
        data = [1, 2, 3]
        
        with self.assertRaises(ValueError):
            self.processor.filter_data(data, "not a function")
    
    def test_cache_operations(self):
        """测试缓存操作"""
        # 测试缓存设置
        self.processor.cache_data("key1", "value1")
        self.assertEqual(self.processor.get_cached_data("key1"), "value1")
        
        # 测试获取不存在的键
        self.assertIsNone(self.processor.get_cached_data("nonexistent"))
        
        # 测试清空缓存
        self.processor.clear_cache()
        self.assertIsNone(self.processor.get_cached_data("key1"))
    
    def test_cache_data_with_invalid_key(self):
        """测试无效缓存键"""
        with self.assertRaises(TypeError):
            self.processor.cache_data(123, "value")
    
    def test_validate_data_format_with_valid_data(self):
        """测试有效数据格式验证"""
        data = {'name': 'John', 'age': 30}
        schema = {
            'required': ['name', 'age'],
            'types': {'name': str, 'age': int}
        }
        
        result = self.processor.validate_data_format(data, schema)
        self.assertTrue(result)
    
    def test_validate_data_format_with_missing_field(self):
        """测试缺少必需字段"""
        data = {'name': 'John'}
        schema = {
            'required': ['name', 'age'],
            'types': {'name': str, 'age': int}
        }
        
        result = self.processor.validate_data_format(data, schema)
        self.assertFalse(result)
    
    # 注意：transform_data 方法没有测试覆盖
    # 注意：validate_data_format 的一些边界情况也没有完全覆盖


if __name__ == '__main__':
    unittest.main()
