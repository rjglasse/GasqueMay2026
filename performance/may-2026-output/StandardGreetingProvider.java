public class StandardGreetingProvider extends AbstractGreetingProvider {
    @Override
    protected String provide() {
        return ConfigLoader.loadMessage();
    }
}
