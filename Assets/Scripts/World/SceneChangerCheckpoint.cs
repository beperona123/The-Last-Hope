using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;
using TheLastHope.Player;
using TheLastHope.Save;

namespace TheLastHope.World
{
    public class SceneChangerCheckpoint : MonoBehaviour
    {
        private const string TimeCapsule = "Time Capsule 1";

        private static readonly Dictionary<string, string> NextScene = new Dictionary<string, string>
        {
            { Scenes.Tutorial, Scenes.Level1Part1 },
            { Scenes.Level1Part1, Scenes.Level1Part2 },
            { Scenes.Level1Part2, Scenes.Level1Part3 },
            { Scenes.Level1Part3, Scenes.Level1Part4 },
            { Scenes.Level1Part4, Scenes.Level1Final },
            { Scenes.Level1Final, Scenes.Level1Final1 },
            { Scenes.Level1Final1, Scenes.Level1Final2 },
            { Scenes.Level1Final2, Scenes.Chapter2Lava },
            { Scenes.Chapter2Lava, Scenes.Chapter2PowerPlant },
        };

        private void OnTriggerEnter2D(Collider2D other)
        {
            if (!other.CompareTag(Tags.Player))
            {
                return;
            }

            string current = SceneManager.GetActiveScene().name;
            if (!NextScene.TryGetValue(current, out string next))
            {
                return;
            }

            CharacterControl player = other.GetComponent<CharacterControl>();

            // Trava o fim do Capítulo 1 até o jogador carregar a cápsula do tempo
            if (current == Scenes.Level1Final2 && !player.HasItem(TimeCapsule))
            {
                return;
            }

            player.lastCheckpoint = next;
            SaveSystem.SaveLastCheckpointData(player);
            SceneManager.LoadScene(next);
        }
    }
}
