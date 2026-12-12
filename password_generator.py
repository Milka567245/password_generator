import random
import string


def generate_password(length: int = 12) -> str:
    """Сгенерировать случайный пароль заданной длины.

    Пароль состоит из заглавных и строчных латинских букв, цифр и
    символов пунктуации. Гарантируется наличие минимум одного символа
    из каждой группы: одна заглавная буква, одна строчная, одна цифра
    и один символ.

    Args:
        length: длина пароля, не меньше 4.

    Returns:
        Строка с паролем.

    Raises:
        ValueError: если length меньше 4.

    Example:
        >>> generate_password(12)
        'k3$Qm9!zR2#b'
    """
    if length < 4:
        raise ValueError("length must be at least 4")

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = string.punctuation

    # по одному символу из каждой группы — гарантия требования
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(symbols),
    ]

    # остальные позиции заполняем из общего набора
    pool = uppercase + lowercase + digits + symbols
    password += [random.choice(pool) for _ in range(length - 4)]

    random.shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    print(generate_password())
    print(generate_password(16))