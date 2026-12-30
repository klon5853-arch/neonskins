package neonskins;

import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.text.Text;
import net.minecraft.util.Identifier;

public class SkinScreen extends Screen {
    private static final String[] TABS = {"Мечи", "Броня", "Жемчуг", "Тотемы"};
    private static final String[] KINDS = {"sword", "chestplate", "pearl", "totem"};
    private static final String[] NAMES = {"Рубин", "Изумруд", "Аметист", "Огонь", "Лёд", "Яд", "Тень", "Сакура",
            "Сапфир", "Золото", "Бирюза", "Снег", "Кровь", "Солнце", "Медь", "Океан"};
    private static int tab = 0;

    public SkinScreen() {
        super(Text.literal("Neon Skins"));
    }

    private int selected() {
        Config c = Config.current;
        return switch (tab) {
            case 0 -> c.sword;
            case 1 -> c.armor;
            case 2 -> c.pearl;
            default -> c.totem;
        };
    }

    private void select(int value) {
        Config c = Config.current;
        switch (tab) {
            case 0 -> c.sword = value;
            case 1 -> c.armor = value;
            case 2 -> c.pearl = value;
            default -> c.totem = value;
        }
        Config.save();
        clearAndInit();
    }

    @Override
    protected void init() {
        for (int i = 0; i < TABS.length; i++) {
            int index = i;
            String label = i == tab ? "> " + TABS[i] + " <" : TABS[i];
            addDrawableChild(ButtonWidget.builder(Text.literal(label), b -> {
                tab = index;
                clearAndInit();
            }).dimensions(width / 2 - 154 + i * 78, 10, 74, 20).build());
        }
        for (int i = 0; i < NAMES.length; i++) {
            int index = i;
            String label = (selected() == i ? "✔ " : "") + NAMES[i];
            addDrawableChild(ButtonWidget.builder(Text.literal(label), b -> select(index))
                    .dimensions(width / 2 - 154 + (i % 2) * 156, 36 + (i / 2) * 21, 152, 20).build());
        }
        addDrawableChild(ButtonWidget.builder(Text.literal("Обычный вид"), b -> select(-1))
                .dimensions(width / 2 - 75, 208, 150, 20).build());
    }

    @Override
    public void render(DrawContext context, int mouseX, int mouseY, float delta) {
        super.render(context, mouseX, mouseY, delta);
        for (int i = 0; i < NAMES.length; i++) {
            Identifier icon = Identifier.of("neonskins", "textures/item/" + KINDS[tab] + "_" + i + ".png");
            context.drawTexture(RenderLayer::getGuiTextured, icon,
                    width / 2 - 152 + (i % 2) * 156, 38 + (i / 2) * 21, 0, 0, 16, 16, 16, 16);
        }
    }

    @Override
    public boolean shouldPause() {
        return false;
    }
}
