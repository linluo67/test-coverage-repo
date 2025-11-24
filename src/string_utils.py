"""
字符串处理工具函数
"""

import re
from typing import List, Optional


def clean_string(text: str) -> str:
    """
    清理字符串，去除多余空白字符
    :param text: 输入字符串
    :return: 清理后的字符串
    """
    if not isinstance(text, str):
        return ""
    
    # 去除首尾空白
    cleaned = text.strip()
    
    # 将多个连续空白字符替换为单个空格
    cleaned = re.sub(r'\s+', ' ', cleaned)
    
    return cleaned


def extract_numbers(text: str) -> List[int]:
    """
    从字符串中提取数字
    :param text: 输入字符串
    :return: 数字列表
    """
    if not text:
        return []
    
    # 使用正则表达式提取数字
    numbers = re.findall(r'\d+', text)
    return [int(num) for num in numbers]


def capitalize_words(text: str) -> str:
    """
    将字符串中每个单词的首字母大写
    :param text: 输入字符串
    :return: 处理后的字符串
    """
    if not text:
        return ""
    
    words = text.split()
    capitalized_words = []
    
    for word in words:
        if len(word) > 0:
            capitalized_word = word[0].upper() + word[1:].lower()
            capitalized_words.append(capitalized_word)
    
    return " ".join(capitalized_words)


def count_character_frequency(text: str) -> dict:
    """
    统计字符频率
    :param text: 输入字符串
    :return: 字符频率字典
    """
    if not text:
        return {}
    
    frequency = {}
    for char in text.lower():
        if char.isalpha():  # 只统计字母
            frequency[char] = frequency.get(char, 0) + 1
    
    return frequency


def find_longest_word(text: str) -> Optional[str]:
    """
    查找最长的单词
    :param text: 输入字符串
    :return: 最长的单词，如果没有则返回None
    """
    if not text:
        return None
    
    words = text.split()
    if not words:
        return None
    
    longest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word
    
    return longest


def reverse_words_order(text: str) -> str:
    """
    颠倒单词顺序 - 没有测试覆盖
    :param text: 输入字符串
    :return: 颠倒单词顺序后的字符串
    """
    if not text:
        return ""
    
    words = text.split()
    return " ".join(reversed(words))


def extract_urls(text: str) -> List[str]:
    """
    从文本中提取URL - 没有测试覆盖
    :param text: 输入文本
    :return: URL列表
    """
    if not text:
        return []
    
    url_pattern = r'https?://(?:[-\w.])+(?:\:[0-9]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?'
    urls = re.findall(url_pattern, text)
    return urls


def mask_sensitive_info(text: str, mask_char: str = '*') -> str:
    """
    遮蔽敏感信息 - 部分测试覆盖
    :param text: 输入文本
    :param mask_char: 遮蔽字符
    :return: 遮蔽后的文本
    """
    if not text:
        return text
    
    # 遮蔽邮箱地址
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    masked_text = re.sub(email_pattern, lambda m: m.group(0)[:3] + mask_char * (len(m.group(0)) - 6) + m.group(0)[-3:], text)
    
    # 遮蔽电话号码（简单模式）
    phone_pattern = r'\b\d{3}-?\d{3,4}-?\d{4}\b'
    masked_text = re.sub(phone_pattern, mask_char * 11, masked_text)
    
    return masked_text
