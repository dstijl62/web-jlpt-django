class EnglishRouter:
    """
    Router này sẽ điều hướng các bảng của app_english sang DB mới (db_ngoaingu),
    và giữ nguyên các bảng cũ (app, auth, admin) ở DB mặc định (default).
    """

    def db_for_read(self, model, **hints):
        if model._meta.app_label == "app_english":
            return "db_ngoaingu"
        return "default"

    def db_for_write(self, model, **hints):
        if model._meta.app_label == "app_english":
            return "db_ngoaingu"
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        # Cho phép liên kết nếu 2 object cùng nằm trong 1 DB
        if obj1._state.db == obj2._state.db:
            return True
        # HOẶC nếu 1 trong 2 object là User (thuộc app auth)
        if obj1._meta.app_label == "auth" or obj2._meta.app_label == "auth":
            return True
        return False

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == "app_english":
            return db == "db_ngoaingu"
        # Cho phép các bảng hệ thống (auth, admin, sessions...) chạy trên cả 2 DB
        elif app_label in ["auth", "admin", "sessions", "contenttypes"]:
            return True
        # Các app cũ (app đồ ăn) thì chỉ chạy trên default
        elif app_label == "app":
            return db == "default"
        return None
