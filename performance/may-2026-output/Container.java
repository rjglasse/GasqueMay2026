import java.util.*;
import java.util.logging.Logger;

public final class Container implements AutoCloseable {
    private static final Logger LOG = Logger.getLogger("Container");
    private final Map<Class<?>, Object> bindings = new HashMap<>();

    public <T> void bind(Class<T> type, T impl) { bindings.put(type, impl); }
    @SuppressWarnings("unchecked")
    public <T> T resolve(Class<T> type) { return (T) bindings.get(type); }

    @Override public void close() { LOG.info("Container closed."); }
}
