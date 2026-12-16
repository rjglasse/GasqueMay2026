# hello-world

`HelloWorld` depends on `IGreetable`, resolved via `GreetingFactory`,
which returns a `StandardGreetingProvider` extending `AbstractGreetingProvider`.
This keeps the entry point free of concrete greeting logic.
