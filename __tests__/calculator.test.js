const Calculator = require('../src/calculator');

describe('Calculator', () => {
    let calculator;

    beforeEach(() => {
        calculator = new Calculator();
    });

    describe('add method', () => {
        test('should add two numbers correctly', () => {
            expect(calculator.add(2, 3)).toBe(5);
            expect(calculator.add(-1, 1)).toBe(0);
            expect(calculator.add(0, 0)).toBe(0);
        });

        test('should throw error for non-number inputs', () => {
            expect(() => calculator.add('2', 3)).toThrow('参数必须是数字');
            expect(() => calculator.add(2, '3')).toThrow('参数必须是数字');
            expect(() => calculator.add(null, 3)).toThrow('参数必须是数字');
        });
    });

    describe('subtract method', () => {
        test('should subtract two numbers correctly', () => {
            expect(calculator.subtract(5, 3)).toBe(2);
            expect(calculator.subtract(1, 1)).toBe(0);
            expect(calculator.subtract(-1, -1)).toBe(0);
        });

        test('should throw error for non-number inputs', () => {
            expect(() => calculator.subtract('5', 3)).toThrow('参数必须是数字');
            expect(() => calculator.subtract(5, null)).toThrow('参数必须是数字');
        });
    });

    describe('multiply method', () => {
        test('should multiply two numbers correctly', () => {
            expect(calculator.multiply(2, 3)).toBe(6);
            expect(calculator.multiply(-2, 3)).toBe(-6);
            expect(calculator.multiply(0, 5)).toBe(0);
        });

        // 注意：这里没有测试类型验证，属于测试覆盖不完全
    });

    describe('divide method', () => {
        test('should divide two numbers correctly', () => {
            expect(calculator.divide(6, 2)).toBe(3);
            expect(calculator.divide(10, 4)).toBe(2.5);
        });

        test('should throw error when dividing by zero', () => {
            expect(() => calculator.divide(5, 0)).toThrow('除数不能为0');
        });

        // 缺少负数除法测试
    });

    describe('square method', () => {
        test('should calculate square correctly', () => {
            expect(calculator.square(3)).toBe(9);
            expect(calculator.square(-3)).toBe(9);
            expect(calculator.square(0)).toBe(0);
        });
    });

    describe('isEven method', () => {
        test('should check if number is even', () => {
            expect(calculator.isEven(2)).toBe(true);
            expect(calculator.isEven(3)).toBe(false);
            expect(calculator.isEven(0)).toBe(true);
        });

        // 缺少非数字类型的测试
    });

    // 注意：factorial 方法完全没有测试覆盖
});
