-- ============================================================================
-- Миграция: Создание таблиц для API-аутентификации
-- СУБД: PostgreSQL 16+
-- ============================================================================

CREATE TABLE api_users (
    id          UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    is_active   BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_api_users_email ON api_users(email);
CREATE INDEX idx_api_users_is_active ON api_users(is_active) WHERE is_active = TRUE;

COMMENT ON TABLE api_users IS 'Пользователи API, аутентифицируемые по JWT-токенам';
COMMENT ON COLUMN api_users.id IS 'Нативный UUID PostgreSQL (16 байт)';
COMMENT ON COLUMN api_users.is_active IS 'Флаг отзыва доступа. FALSE = все токены недействительны';


CREATE TABLE refresh_tokens (
    id          UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    token       VARCHAR(500) NOT NULL UNIQUE,
    user_id     UUID         NOT NULL,
    is_revoked  BOOLEAN      NOT NULL DEFAULT FALSE,
    expires_at  TIMESTAMPTZ  NOT NULL,
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_refresh_tokens_user
        FOREIGN KEY (user_id) REFERENCES api_users(id) ON DELETE CASCADE
);


CREATE INDEX idx_refresh_tokens_token ON refresh_tokens(token);
CREATE INDEX idx_refresh_tokens_user_id ON refresh_tokens(user_id);
CREATE INDEX idx_refresh_tokens_active ON refresh_tokens(user_id, expires_at)
    WHERE is_revoked = FALSE;

COMMENT ON TABLE refresh_tokens IS 'Refresh-токены для ротации access-токенов';
COMMENT ON COLUMN refresh_tokens.token IS 'JWT refresh token (до 500 символов)';
COMMENT ON COLUMN refresh_tokens.expires_at IS 'Время истечения (обычно +365 дней от created_at)';
COMMENT ON COLUMN refresh_tokens.is_revoked IS 'TRUE = токен отозван (logout или компрометация)';