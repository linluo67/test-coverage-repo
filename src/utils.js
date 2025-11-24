/**
 * 工具函数集合
 */

/**
 * 格式化字符串
 * @param {string} str 输入字符串
 * @returns {string} 格式化后的字符串
 */
function formatString(str) {
    if (!str || typeof str !== 'string') {
        return '';
    }
    return str.trim().toLowerCase();
}

/**
 * 验证邮箱格式
 * @param {string} email 邮箱地址
 * @returns {boolean} 是否为有效邮箱
 */
function validateEmail(email) {
    if (!email) {
        return false;
    }
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * 深度拷贝对象
 * @param {Object} obj 要拷贝的对象
 * @returns {Object} 拷贝后的对象
 */
function deepClone(obj) {
    if (obj === null || typeof obj !== 'object') {
        return obj;
    }
    
    if (obj instanceof Date) {
        return new Date(obj.getTime());
    }
    
    if (obj instanceof Array) {
        return obj.map(item => deepClone(item));
    }
    
    const cloned = {};
    for (let key in obj) {
        if (obj.hasOwnProperty(key)) {
            cloned[key] = deepClone(obj[key]);
        }
    }
    return cloned;
}

/**
 * 随机生成ID - 没有测试覆盖
 * @param {number} length ID长度
 * @returns {string} 生成的ID
 */
function generateRandomId(length = 8) {
    const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let result = '';
    for (let i = 0; i < length; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    return result;
}

/**
 * 延迟执行函数 - 没有测试覆盖
 * @param {Function} fn 要执行的函数
 * @param {number} delay 延迟时间(毫秒)
 */
function delayExecution(fn, delay) {
    setTimeout(fn, delay);
}

module.exports = {
    formatString,
    validateEmail,
    deepClone,
    generateRandomId,
    delayExecution
};
