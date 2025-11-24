const { formatString, validateEmail, deepClone } = require('../src/utils');

describe('Utils', () => {
    
    describe('formatString function', () => {
        test('should format string correctly', () => {
            expect(formatString('  Hello World  ')).toBe('hello world');
            expect(formatString('UPPERCASE')).toBe('uppercase');
            expect(formatString('MiXeD cAsE')).toBe('mixed case');
        });

        test('should handle edge cases', () => {
            expect(formatString('')).toBe('');
            expect(formatString(null)).toBe('');
            expect(formatString(undefined)).toBe('');
        });

        test('should handle non-string inputs', () => {
            expect(formatString(123)).toBe('');
            expect(formatString({})).toBe('');
        });
    });

    describe('validateEmail function', () => {
        test('should validate correct email formats', () => {
            expect(validateEmail('test@example.com')).toBe(true);
            expect(validateEmail('user.name@domain.co.uk')).toBe(true);
            expect(validateEmail('123@456.789')).toBe(true);
        });

        test('should reject invalid email formats', () => {
            expect(validateEmail('invalid-email')).toBe(false);
            expect(validateEmail('test@')).toBe(false);
            expect(validateEmail('@example.com')).toBe(false);
            expect(validateEmail('test..test@example.com')).toBe(false);
        });

        test('should handle empty or null inputs', () => {
            expect(validateEmail('')).toBe(false);
            expect(validateEmail(null)).toBe(false);
            expect(validateEmail(undefined)).toBe(false);
        });
    });

    describe('deepClone function', () => {
        test('should clone primitive values', () => {
            expect(deepClone(5)).toBe(5);
            expect(deepClone('hello')).toBe('hello');
            expect(deepClone(true)).toBe(true);
            expect(deepClone(null)).toBe(null);
        });

        test('should clone arrays', () => {
            const arr = [1, 2, [3, 4]];
            const cloned = deepClone(arr);
            
            expect(cloned).toEqual(arr);
            expect(cloned).not.toBe(arr);
            expect(cloned[2]).not.toBe(arr[2]);
        });

        test('should clone objects', () => {
            const obj = { a: 1, b: { c: 2 } };
            const cloned = deepClone(obj);
            
            expect(cloned).toEqual(obj);
            expect(cloned).not.toBe(obj);
            expect(cloned.b).not.toBe(obj.b);
        });

        test('should clone dates', () => {
            const date = new Date('2023-01-01');
            const cloned = deepClone(date);
            
            expect(cloned).toEqual(date);
            expect(cloned).not.toBe(date);
        });

        // 缺少复杂对象的边界情况测试
    });

    // 注意：generateRandomId 和 delayExecution 函数完全没有测试覆盖
});
