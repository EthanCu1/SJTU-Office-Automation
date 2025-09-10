from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import InvalidSessionIdException
import time

class BrowserController:
    def __init__(self, debug_port=9222):
        self.debug_port = debug_port
        self.driver = None
        self.current_tab = None

    def connect(self):
        """连接到已开启调试模式的浏览器"""
        chrome_options = Options()
        chrome_options.add_experimental_option("debuggerAddress", f"localhost:{self.debug_port}")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            print(f"已成功连接到端口 {self.debug_port} 上的浏览器")
            # 初始化当前标签页
            if self.driver.window_handles:
                self.current_tab = self.driver.current_window_handle
            return self.driver
        except Exception as e:
            print(f"连接浏览器失败: {str(e)}")
            self.driver = None
            return None

    def is_session_valid(self):
        """检查会话是否有效"""
        if not self.driver:
            return False
        try:
            # 通过获取当前窗口句柄来验证会话
            self.driver.current_window_handle
            return True
        except InvalidSessionIdException:
            return False
        except Exception:
            return False

    def open_url(self, url, new_tab=False):
        """打开指定URL"""
        if not self.is_session_valid():
            raise Exception("会话已失效，请重新连接浏览器")
            
        if new_tab:
            self.driver.execute_script(f"window.open('{url}');")
            # 切换到新打开的标签页
            self.driver.switch_to.window(self.driver.window_handles[-1])
        else:
            self.driver.get(url)
            
        self.current_tab = self.driver.current_window_handle
        print(f"已在{'新标签页' if new_tab else '当前标签页'}打开: {url}")

    def close_url(self, url=None):
        """关闭指定URL的标签页"""
        if not self.is_session_valid():
            raise Exception("会话已失效，请重新连接浏览器")
            
        # 保存原始标签页句柄
        original_tab = self.driver.current_window_handle
        target_handle = None
        
        if url:
            # 查找并关闭指定URL的标签页
            for handle in self.driver.window_handles:
                self.driver.switch_to.window(handle)
                if url in self.driver.current_url:
                    target_handle = handle
                    break
                    
            if target_handle:
                self.driver.close()
                print(f"已关闭包含URL的标签页: {url}")
                
                # 检查是否还有剩余标签页
                if self.driver.window_handles:
                    # 如果关闭的是当前标签页，切换到第一个标签页
                    if target_handle == self.current_tab:
                        self.driver.switch_to.window(self.driver.window_handles[0])
                        self.current_tab = self.driver.window_handles[0]
                    else:
                        # 切换回原来的标签页
                        self.driver.switch_to.window(original_tab)
                        self.current_tab = original_tab
                else:
                    # 所有标签页都已关闭，会话即将失效
                    self.current_tab = None
                    print("所有标签页已关闭，会话将失效")
            else:
                print(f"未找到包含URL的标签页: {url}")
                # 切换回原来的标签页
                self.driver.switch_to.window(original_tab)
        else:
            # 关闭当前标签页
            if len(self.driver.window_handles) > 1:
                current_handle = self.driver.current_window_handle
                self.driver.close()
                # 切换到第一个标签页
                self.driver.switch_to.window(self.driver.window_handles[0])
                self.current_tab = self.driver.window_handles[0]
                print("已关闭当前标签页")
            else:
                print("无法关闭最后一个标签页（会导致会话失效）")


    def click_element_by_xpath(self, xpath, wait_time=10):
        if not self.is_session_valid():
            raise Exception("会话已失效，请重新连接浏览器")
        
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.by import By
        
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            element.click()
            print(f"成功点击XPath: {xpath}")
            return True
        except Exception as e:
            print(f"点击元素失败: {str(e)}")
            return False

if __name__ == "__main__":
    controller = BrowserController(debug_port=9222)

    if not controller.connect():
        raise Exception("无法连接到浏览器，请确保已开启调试模式")
    
    controller.open_url("https://www.example.com")
    time.sleep(5)
    
    controller.open_url("https://www.baidu.com", new_tab=True)
    time.sleep(15)
    
    controller.close_url("https://www.example.com")
    time.sleep(5)
    
    # 检查会话是否仍然有效
    if controller.is_session_valid():
        controller.close_url()  # 关闭当前标签页（百度）
        time.sleep(2)
    else:
        print("会话已失效，无法继续操作")
        
