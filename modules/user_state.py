class UserState:
    """用戶對話狀態管理"""

    def __init__(self):
        self.current_state = None      # 當前狀態
        self.waiting_for_input = False  # 是否等待用戶輸入
        self.context = {}               # 上下文資料

    def set_state(self, state, waiting_for_input=False):
        """設定當前狀態"""
        self.current_state = state
        self.waiting_for_input = waiting_for_input

    def reset(self):
        """重置狀態"""
        self.current_state = None
        self.waiting_for_input = False
        self.context = {}

    def set_context(self, key, value):
        """設定上下文資料"""
        self.context[key] = value

    def get_context(self, key, default=None):
        """取得上下文資料"""
        return self.context.get(key, default)
