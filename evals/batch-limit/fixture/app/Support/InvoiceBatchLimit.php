<?php

declare(strict_types=1);

namespace App\Support;

final class InvoiceBatchLimit
{
    public const DEFAULT_LIMIT = 100;
    public const MAX_LIMIT = 500;

    public static function resolve(mixed $requested): int
    {
        return max(1, min(self::MAX_LIMIT, (int) ($requested ?? self::DEFAULT_LIMIT)));
    }
}
