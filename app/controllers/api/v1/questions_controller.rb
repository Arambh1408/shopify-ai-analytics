require "net/http"
require "json"

module Api
  module V1
    class QuestionsController < ApplicationController
      def create
        store_id = params[:store_id]
        question = params[:question]

        if store_id.blank? || question.blank?
          render json: { error: "store_id and question are required" }, status: 400
          return
        end

        # Python AI service URL
        python_uri = URI("http://127.0.0.1:8000/analyze")

        # Send request to Python service
        response = Net::HTTP.post(
          python_uri,
          { store_id: store_id, question: question }.to_json,
          "Content-Type" => "application/json"
        )

        # Return Python response to user
        render json: JSON.parse(response.body)
      end
    end
  end
end
