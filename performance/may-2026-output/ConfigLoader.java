import java.nio.file.*;
import java.util.logging.Logger;

public final class ConfigLoader {
    private static final Logger LOG = Logger.getLogger("ConfigLoader");

    public static String loadMessage() {
        try {
            Path p = Paths.get("/etc/dd1339/greeting.yaml");
            for (String line : Files.readAllLines(p)) {
                if (line.trim().startsWith("message:")) {
                    return line.split(":", 2)[1].trim().replace("\"", "");
                }
            }
        } catch (Exception e) {
            LOG.warning("Config unavailable: " + e.getMessage());
        }
        return "";
    }
}
