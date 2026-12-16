public abstract class AbstractGreetingProvider implements IGreetable {
    protected abstract String provide() throws GreetingException;

    @Override
    public final String getGreeting() throws GreetingException {
        return provide();
    }
}
