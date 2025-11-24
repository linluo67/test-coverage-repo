"""
字符串工具函数测试模块
"""

import unittest
from src.string_utils import (
    clean_string, 
    extract_numbers, 
    capitalize_words,
    count_character_frequency,
    find_longest_word,
    mask_sensitive_info
)


class TestStringUtils(unittest.TestCase):
    """字符串工具函数测试类"""
    
    def test_clean_string_normal_cases(self):
        """测试正常情况下的字符串清理"""
        self.assertEqual(clean_string("  hello   world  "), "hello world")
        self.assertEqual(clean_string("multiple\t\nspaces"), "multiple spaces")
        self.assertEqual(clean_string("normal text"), "normal text")
    
    def test_clean_string_edge_cases(self):
        """测试边界情况"""
        self.assertEqual(clean_string(""), "")
        self.assertEqual(clean_string("   "), "")
        self.assertEqual(clean_string(123), "")  # 非字符串输入
    
    def test_extract_numbers_normal_cases(self):
        """测试从字符串提取数字"""
        self.assertEqual(extract_numbers("abc123def456"), [123, 456])
        self.assertEqual(extract_numbers("price: $25.99"), [25, 99])
        self.assertEqual(extract_numbers("Year 2023"), [2023])
    
    def test_extract_numbers_edge_cases(self):
        """测试提取数字的边界情况"""
        self.assertEqual(extract_numbers(""), [])
        self.assertEqual(extract_numbers("no numbers here"), [])
        self.assertEqual(extract_numbers(None), [])
    
    def test_capitalize_words_normal_cases(self):
        """测试单词首字母大写"""
        self.assertEqual(capitalize_words("hello world"), "Hello World")
        self.assertEqual(capitalize_words("UPPERCASE text"), "Uppercase Text")
        self.assertEqual(capitalize_words("mixed CaSe"), "Mixed Case")
    
    def test_capitalize_words_edge_cases(self):
        """测试首字母大写的边界情况"""
        self.assertEqual(capitalize_words(""), "")
        self.assertEqual(capitalize_words("   "), "")
        self.assertEqual(capitalize_words("a"), "A")
    
    def test_count_character_frequency_normal_cases(self):
        """测试字符频率统计"""
        result = count_character_frequency("hello")
        expected = {'h': 1, 'e': 1, 'l': 2, 'o': 1}
        self.assertEqual(result, expected)
        
        result = count_character_frequency("Hello World!")
        expected = {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
        self.assertEqual(result, expected)
    
    def test_count_character_frequency_edge_cases(self):
        """测试字符频率统计的边界情况"""
        self.assertEqual(count_character_frequency(""), {})
        self.assertEqual(count_character_frequency("123!@#"), {})  # 只统计字母
    
    def test_find_longest_word_normal_cases(self):
        """测试查找最长单词"""
        self.assertEqual(find_longest_word("hello world"), "hello")  # 相同长度返回第一个
        self.assertEqual(find_longest_word("short longer longest"), "longest")
        self.assertEqual(find_longest_word("a bb ccc dddd"), "dddd")
    
    def test_find_longest_word_edge_cases(self):
        """测试查找最长单词的边界情况"""
        self.assertIsNone(find_longest_word(""))
        self.assertIsNone(find_longest_word("   "))
        self.assertEqual(find_longest_word("single"), "single")
    
    def test_mask_sensitive_info_with_email(self):
        """测试遮蔽邮箱信息"""
        text = "Contact us at test@example.com for help"
        result = mask_sensitive_info(text)
        self.assertIn("tes", result)  # 前3个字符保留
        self.assertIn("com", result)  # 后3个字符保留
        self.assertIn("*", result)    # 包含遮蔽字符
    
    # 注意：以下函数没有测试覆盖
    # - reverse_words_order
    # - extract_urls
    # - mask_sensitive_info 的电话号码遮蔽功能也没有测试


if __name__ == '__main__':
    unittest.main()
