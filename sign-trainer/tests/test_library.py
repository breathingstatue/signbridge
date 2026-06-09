import unittest
from pathlib import Path

from signbridge_trainer.library import (
    load_dataset_manifests,
    load_dictionary_sources,
    load_language_braille_pairings,
    load_braille_codes,
    load_feed_handles,
    load_movement_templates,
    load_sign_languages,
    load_training_plan,
    validate_training_plan,
)
from signbridge_trainer.global_training import build_global_readiness, plan_global_training_jobs
from signbridge_trainer.template_matcher import match_sequence_file


class LibraryTests(unittest.TestCase):
    def test_loads_sign_languages(self):
        languages = load_sign_languages()
        self.assertTrue(any(language.id == "fse" for language in languages))

    def test_loads_braille_codes(self):
        codes = load_braille_codes()
        self.assertTrue(any(code.id == "fi-braille" for code in codes))

    def test_loads_language_braille_pairings(self):
        pairings = load_language_braille_pairings()
        self.assertTrue(any(pairing.sign_language_id == "fse" for pairing in pairings))

    def test_loads_feed_handles(self):
        feeds = load_feed_handles()
        self.assertTrue(any(feed.id == "keypoint-manifest" for feed in feeds))

    def test_loads_dictionary_sources(self):
        sources = load_dictionary_sources()
        self.assertTrue(any(source["id"] == "asl-lex" for source in sources))

    def test_loads_movement_templates(self):
        templates = load_movement_templates()
        self.assertTrue(any(template.label == "PLEASE_STAND" for template in templates))

    def test_template_matcher_finds_sample(self):
        result = match_sequence_file(Path("samples/keypoints/fse-please-stand.sample.json"), "fse")
        self.assertEqual(result["bestMatch"]["template"]["label"], "PLEASE_STAND")
        self.assertTrue(result["bestMatch"]["passesThreshold"])

    def test_training_plan_validates(self):
        plan = load_training_plan(Path("configs/training-example.json"))
        self.assertEqual(validate_training_plan(plan), [])

    def test_loads_dataset_manifests(self):
        datasets = load_dataset_manifests()
        self.assertTrue(any(dataset.sign_language_id == "fse" for dataset in datasets))

    def test_global_readiness_blocks_without_data(self):
        readiness = build_global_readiness()
        self.assertEqual(readiness["summary"]["registeredSignLanguages"], 159)
        self.assertEqual(readiness["summary"]["readyLanguages"], 0)
        jobs = plan_global_training_jobs(readiness)
        self.assertEqual(jobs["summary"]["plannedJobs"], 0)


if __name__ == "__main__":
    unittest.main()
