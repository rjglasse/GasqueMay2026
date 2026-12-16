import java.util.logging.Logger;

public class HelloWorld {
    private static final Logger LOG = Logger.getLogger("HelloWorld");
    public static void main(String[] args) throws GreetingException {
        try (Container c = new Container()) {
            c.bind(IGreetable.class, GreetingFactory.create());
            GreetingStrategy strat = GreetingStrategy.STANDARD;
            LOG.info("Strategy: " + strat);
            System.out.println(c.resolve(IGreetable.class).getGreeting());
        }
    }
}
