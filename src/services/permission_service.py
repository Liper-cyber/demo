"""Матрица доступов: роль -> набор разрешённых функций приложения.

'catalog' — каталог товаров (базовая функция, доступна всем ролям);
'test'    — тестовая вкладка (дополнительная функция, можно ограничить).

Чтобы ограничить/расширить доступ для конкретной роли — просто измените
состав множества для нужной роли ниже.
"""

ROLE_PERMISSIONS = {
    'Администратор': {'catalog' , 'test'},
    'Менеджер':      {'catalog' , 'test'},
    'Сотрудник':     {'catalog'},
    'Клиент':        {'catalog'},
}

# Разрешения по умолчанию (для неизвестных/пустых ролей).
# По умолчанию показываем и тестовую вкладку, чтобы её было видно.
# Для режима «least privilege» уберите отсюда 'test'.
DEFAULT_PERMISSIONS = {'catalog' , 'test'}


def get_allowed_features(role):
    if not role:
        return DEFAULT_PERMISSIONS
    return ROLE_PERMISSIONS.get(role.strip() , DEFAULT_PERMISSIONS)


def has_permission(role , feature) -> bool:
    return feature in get_allowed_features(role)