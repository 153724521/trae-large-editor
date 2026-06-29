"""
Large Editor 测试示例
演示如何使用 large_delete.py 脚本
"""

# 测试文件：演示删除操作
# 这个文件有大量重复内容用于测试

def test_function_1():
    print("Test function 1")
    console.log("Debug message 1")
    console.log("Debug message 2")
    console.log("Debug message 3")
    # TODO: Fix this later
    # TODO: Add error handling
    pass

def test_function_2():
    print("Test function 2")
    console.log("Debug message 4")
    console.log("Debug message 5")
    console.log("Debug message 6")
    # TODO: Optimize performance
    # TODO: Add tests
    pass

def test_function_3():
    print("Test function 3")
    console.log("Debug message 7")
    console.log("Debug message 8")
    console.log("Debug message 9")
    # TODO: Update documentation
    # TODO: Review code
    pass

# 模拟一个需要删除的大型函数
def legacy_function_to_delete():
    """
    这是一个旧的函数，包含大量代码需要删除
    假设这个函数有200多行
    """
    print("Legacy function start")

    # 大量重复的测试代码
    for i in range(200):
        print(f"Line {i}")
        console.log(f"Debug {i}")
        # TODO: Remove this loop

    print("Legacy function end")

# 主程序
if __name__ == "__main__":
    print("Main program start")

    test_function_1()
    test_function_2()
    test_function_3()

    # 这个旧函数需要删除
    legacy_function_to_delete()

    print("Main program end")

"""
测试命令示例：

1. 删除指定行范围（假设legacy_function_to_delete在第30-235行）：
   python scripts/large_delete.py test_example.py --lines 30 235

2. 删除所有console.log语句：
   python scripts/large_delete.py test_example.py --pattern "console\.log.*"

3. 删除所有TODO注释：
   python scripts/large_delete.py test_example.py --pattern "# TODO:.*"

4. 删除第1-30行内的print语句：
   python scripts/large_delete.py test_example.py --pattern "print.*" --start 1 --end 30
"""