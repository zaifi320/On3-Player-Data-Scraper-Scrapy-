import scrapy
import json
import re

class On3Spider(scrapy.Spider):
    name = "main"
    start_urls = [
        "https://www.on3.com/rivals/rankings/player/football/2008/"
    ]

    def parse(self, response):
        next_data_str = response.css("script#__NEXT_DATA__::text").get()
        if not next_data_str:
            return

        try:
            next_data = json.loads(next_data_str)
            build_id = next_data.get("buildId")
            if not build_id:
                return

            match = re.search(r'/rivals/rankings/([^/]+)/([^/]+)/', response.url)
            if match:
                ranking_type = match.group(1)
                default_sport = match.group(2)
            else:
                ranking_type = "player"
                default_sport = "football"


            sports = ["football", "basketball", "softball"]
            if default_sport not in sports:
                sports.append(default_sport)

            for sport in sports:
                for year in range(2002, 2029):
                    json_url = f"https://www.on3.com/_next/data/{build_id}/rivals/rankings/{ranking_type}/{sport}/{year}.json?rankingType={ranking_type}&sport={sport}&year={year}"
                    self.logger.info(f"Queueing JSON URL for sport {sport}, year {year}: {json_url}")
                    yield scrapy.Request(json_url, callback=self.parse_json_data)

        except Exception as e:
            self.logger.error(f"Error resolving build ID or queueing requests: {str(e)}")

    def parse_json_data(self, response):
        try:
            data = json.loads(response.text)
            player_list = data.get("pageProps", {}).get("playerData", {}).get("list", [])
            for player in player_list:
                person = player.get("person", {})
                status = person.get("status", {})
                rating = person.get("rating", {})
                high_school = person.get("highSchool", {})
                college_team = player.get("collegeTeam", {}) or {}
                
                commitment_date = status.get("commitmentDate")
                if commitment_date and "T" in commitment_date:
                    commitment_date = commitment_date.split("T")[0]
                
                predictions = []
                for pred in person.get("predictions", []):
                    predictions.append({
                        "team": pred.get("organization", {}).get("fullName"),
                        "confidence_percent": pred.get("percent")
                    })
                
                age = person.get("age")
                if age is None:
                    continue
                    
                item = {
                    "name": person.get("name"),
                    "age": age,
                    "sport": person.get("defaultSport", {}).get("name"),
                    "position": person.get("positionAbbreviation"),
                    "height": person.get("formattedHeight"),
                    "weight": person.get("weight"),
                    "hometown": person.get("homeTownName"),
                    "state": player.get("stateAbbreviation"),
                    "high_school": high_school.get("fullName"),
                    "stars": rating.get("stars"),
                    "rating_score": rating.get("rating"),
                    "national_rank": rating.get("nationalRank"),
                    "position_rank": rating.get("positionRank"),
                    "state_rank": rating.get("stateRank"),
                    "committed": status.get("isCommitted"),
                    "signed": status.get("isSigned"),
                    "commitment_date": commitment_date,
                    "team": college_team.get("fullName"),
                    "jersey_number": player.get("jerseyNumber"),
                    "nil_value": player.get("nilValue"),
                    "class_year": person.get("classYear"),
                    "profile_url": f"https://www.on3.com/rivals/{person.get('slug')}/",
                    "predictions": predictions
                }
                yield item
                
        except json.JSONDecodeError:
            self.logger.error(f"Failed to decode JSON response from {response.url}")
        except Exception as e:
            self.logger.error(f"An error occurred while parsing {response.url}: {str(e)}")
