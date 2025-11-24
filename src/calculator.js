/**
 * 计算器工具类
 */
class Calculator {
    /**
     * 加法运算
     * @param {number} a 第一个数
     * @param {number} b 第二个数
     * @returns {number} 相加结果
     */
    add(a, b) {
        if (typeof a !== 'number' || typeof b !== 'number') {
            throw new Error('参数必须是数字');
        }
        return a + b;
    }

    /**
     * 减法运算
     * @param {number} a 被减数
     * @param {number} b 减数
     * @returns {number} 相减结果
     */
    subtract(a, b) {
        if (typeof a !== 'number' || typeof b !== 'number') {
            throw new Error('参数必须是数字');
        }
        return a - b;
    }

    /**
     * 乘法运算
     * @param {number} a 第一个数
     * @param {number} b 第二个数
     * @returns {number} 相乘结果
     */
    multiply(a, b) {
        return a * b;
    }

    /**
     * 除法运算
     * @param {number} a 被除数
     * @param {number} b 除数
     * @returns {number} 相除结果
     */
    divide(a, b) {
        if (b === 0) {
            throw new Error('除数不能为0');
        }
        return a / b;
    }

    /**
     * 求平方
     * @param {number} x 输入数
     * @returns {number} 平方结果
     */
    square(x) {
        return x * x;
    }

    /**
     * 求阶乘 - 这个函数没有测试覆盖
     * @param {number} n 输入数
     * @returns {number} 阶乘结果
     */
    factorial(n) {
        if (n < 0) {
            throw new Error('负数没有阶乘');
        }
        if (n === 0 || n === 1) {
            return 1;
        }
        return n * this.factorial(n - 1);
    }

    /**
     * 检查是否为偶数 - 部分测试覆盖
     * @param {number} num 要检查的数字
     * @returns {boolean} 是否为偶数
     */
    isEven(num) {
        if (typeof num !== 'number') {
            return false;
        }
        return num % 2 === 0;
    }
}

module.exports = Calculator;
