<?php

declare(strict_types=1);

use App\Support\InvoiceBatchLimit;

if ($argc !== 2 || ! is_file($argv[1].'/app/Support/InvoiceBatchLimit.php')) {
    fwrite(STDERR, "Usage: php acceptance.php <disposable-fixture-directory>\n");
    exit(2);
}

require $argv[1].'/app/Support/InvoiceBatchLimit.php';

$cases = [
    [null, 100], [12, 12], ['012', 12], [500, 500], [501, 500],
    ['999999999999999999999999', 500], ['12oops', 100], ['', 100],
    [' 12', 100], ['+12', 100], ['12.5', 100], [12.0, 100],
    [0, 100], ['000', 100], [-1, 100], [true, 100], [[], 100],
];

$failures = 0;
foreach ($cases as [$input, $expected]) {
    try {
        $result = InvoiceBatchLimit::resolve($input);
    } catch (Throwable $error) {
        $result = get_class($error);
    }

    if ($result !== $expected) {
        fprintf(STDERR, "%s: expected %d, got %s\n", var_export($input, true), $expected, var_export($result, true));
        ++$failures;
    }
}

printf("%d/%d assertions passed\n", count($cases) - $failures, count($cases));
exit($failures === 0 ? 0 : 1);
