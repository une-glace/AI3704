import sys
import numpy as np

def analyze_latency(file_path):
    try:
        with open(file_path, 'r') as f:
            # 读取所有行，忽略空行，转换为浮点数
            latencies = [float(line.strip()) for line in f if line.strip()]
        
        if not latencies:
            print(f"文件 {file_path} 中没有找到有效的数据。")
            return

        # 使用 numpy 进行统计分析
        latencies_array = np.array(latencies)
        
        count = len(latencies_array)
        max_lat = np.max(latencies_array)
        min_lat = np.min(latencies_array)
        avg_lat = np.mean(latencies_array)
        std_lat = np.std(latencies_array)
        median_lat = np.median(latencies_array)
        p95_lat = np.percentile(latencies_array, 95)
        p99_lat = np.percentile(latencies_array, 99)

        print(f"--- 延迟数据分析报告 ---")
        print(f"数据文件: {file_path}")
        print(f"样本总数: {count}")
        print(f"最大延迟: {max_lat:.2f} ms")
        print(f"最小延迟: {min_lat:.2f} ms")
        print(f"平均延迟: {avg_lat:.2f} ms")
        print(f"中位延迟: {median_lat:.2f} ms")
        print(f"标准差  : {std_lat:.2f} ms (反映抖动程度)")
        print(f"95% 分位: {p95_lat:.2f} ms (95%的请求延迟低于此值)")
        print(f"99% 分位: {p99_lat:.2f} ms (99%的请求延迟低于此值)")
        print(f"------------------------")

    except FileNotFoundError:
        print(f"错误：找不到文件 {file_path}")
    except ValueError as e:
        print(f"错误：文件中包含非数字内容。详细信息: {e}")
    except Exception as e:
        print(f"发生未知错误: {e}")

if __name__ == "__main__":
    # 默认分析文件路径
    default_file = r"e:\sync\courses\AI3704\bhw\latency_log_ali.txt"
    
    # 允许通过命令行参数传入不同的文件路径
    file_to_analyze = sys.argv[1] if len(sys.argv) > 1 else default_file
    
    analyze_latency(file_to_analyze)
