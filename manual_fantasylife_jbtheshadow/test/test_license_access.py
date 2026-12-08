from test.bases import WorldTestBase
from ..Game import game_name


class TestLicenseAccess(WorldTestBase):
    game = game_name

    options = {
        "include_licenses": True,
        "licenses_progressive": True,
        "include_chapters": True,
        "include_dlc": True,
        "licenses_max_rank": 8
    }

    lives = ["Paladin", "Mercenary", "Hunter", "Magician", "Miner", "Woodcutter", "Angler", "Cook", "Blacksmith", "Carpenter", "Tailor", "Alchemist"]

    def test_fledgling_licenses(self) -> None:
        for life in self.lives:
            if self.world.starting_life == life:
                # This breaks the test for fledgling, apparently can't pass an empty item list?
                continue

            locations = [f"Started a new Life as {"an" if life.startswith("A") else "a"} {life}"]
            items = [[f"Progressive {life} License"]]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_apprentice_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became an Apprentice {life}"]
            count = 2 if life != self.world.starting_life else 1
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"]]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_adept_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became an Adept {life}"]
            count = 3 if life != self.world.starting_life else 2
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 3]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_expert_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became an Expert {life}"]
            count = 4 if life != self.world.starting_life else 3
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 5]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_master_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became a Master {life}"]
            count = 5 if life != self.world.starting_life else 4
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 6]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_hero_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became a Hero {life}"]
            count = 6 if life != self.world.starting_life else 5
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 7]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_legend_licenses(self) -> None:
        for life in self.lives:
            locations = [f"Became a Legend-ranked {life}"]
            count = 7 if life != self.world.starting_life else 6
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 7]

            self.assertAccessDependency(locations, items, only_check_listed=True)

    def test_creator_licenses(self) -> None:
        for life in self.lives:
            locations = [
                f"Found your passion as {"an" if life.startswith("A") else "a"} {life}",
                f"Became a Creator {life}"
            ]
            count = 8 if life != self.world.starting_life else 7
            items = [[f"Progressive {life} License"] * count + ["Progressive Chapter"] * 8]

            self.assertAccessDependency(locations, items, only_check_listed=True)
