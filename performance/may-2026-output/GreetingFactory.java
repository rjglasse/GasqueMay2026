public final class GreetingFactory {
    private GreetingFactory() {}
    public static IGreetable create() {
        return new StandardGreetingProvider();
    }
}
