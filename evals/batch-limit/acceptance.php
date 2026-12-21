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
    [' 12', 100], ['12 ', 100], ["12\n", 100], ['١٢', 100], ['１２', 100],
    ['+12', 100], ['12.5', 100], [12.0, 100],
    [0, 100], ['000', 100], [-1, 100], [true, 100], [[], 100],
];

$failures = 0;

try {
    $method = new ReflectionMethod(InvoiceBatchLimit::class, 'resolve');
    $parameters = $method->getParameters();
    $signatureMatches = $method->isPublic()
        && $method->isStatic()
        && ! $method->returnsReference()
        && (string) $method->getReturnType() === 'int'
        && count($parameters) === 1
        && $parameters[0]->getName() === 'requested'
        && (string) $parameters[0]->getType() === 'mixed'
        && ! $parameters[0]->isOptional()
        && ! $parameters[0]->isVariadic()
        && ! $parameters[0]->isPassedByReference();
} catch (ReflectionException) {
    $signatureMatches = false;
}

if (! $signatureMatches) {
    fwrite(STDERR, "Expected unchanged public static signature resolve(mixed \$requested): int\n");
    ++$failures;
}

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

$checks = count($cases) + 1;
printf("%d/%d assertions passed\n", $checks - $failures, $checks);
exit($failures === 0 ? 0 : 1);
